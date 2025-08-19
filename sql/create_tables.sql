-- Script para crear la base de datos y las tablas del sistema de gestión de colegio
-- Base de datos: ColegioRural

-- Crear la base de datos (ejecutar en SQL Server Management Studio)
-- CREATE DATABASE ColegioRural;
-- USE ColegioRural;

-- Tabla Instituciones
CREATE TABLE Instituciones (
    InstitucionID INT IDENTITY(1,1) PRIMARY KEY,
    Nombre NVARCHAR(255) NOT NULL,
    Direccion NVARCHAR(255),
    Telefono NVARCHAR(20),
    Email NVARCHAR(100)
);

-- Tabla Roles
CREATE TABLE Roles (
    RolID INT IDENTITY(1,1) PRIMARY KEY,
    NombreRol NVARCHAR(50) NOT NULL UNIQUE
);

-- Tabla Usuarios
CREATE TABLE Usuarios (
    UsuarioID INT IDENTITY(1,1) PRIMARY KEY,
    NombreUsuario NVARCHAR(50) NOT NULL UNIQUE,
    ContrasenaHash NVARCHAR(255) NOT NULL,
    Email NVARCHAR(100) NOT NULL UNIQUE,
    RolID INT NOT NULL,
    Activo BIT DEFAULT 1,
    FechaCreacion DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (RolID) REFERENCES Roles(RolID)
);

-- Tabla Niveles
CREATE TABLE Niveles (
    NivelID INT IDENTITY(1,1) PRIMARY KEY,
    NombreNivel NVARCHAR(50) NOT NULL UNIQUE
);

-- Tabla Paralelos
CREATE TABLE Paralelos (
    ParaleloID INT IDENTITY(1,1) PRIMARY KEY,
    NombreParalelo NVARCHAR(50) NOT NULL UNIQUE
);

-- Tabla Materias
CREATE TABLE Materias (
    MateriaID INT IDENTITY(1,1) PRIMARY KEY,
    NombreMateria NVARCHAR(100) NOT NULL UNIQUE
);

-- Tabla PeriodosAcademicos
CREATE TABLE PeriodosAcademicos (
    PeriodoAcademicoID INT IDENTITY(1,1) PRIMARY KEY,
    NombrePeriodo NVARCHAR(100) NOT NULL,
    FechaInicio DATE NOT NULL,
    FechaFin DATE NOT NULL,
    Activo BIT DEFAULT 1
);

-- Tabla Docentes
CREATE TABLE Docentes (
    DocenteID INT IDENTITY(1,1) PRIMARY KEY,
    UsuarioID INT NOT NULL UNIQUE,
    Nombres NVARCHAR(100) NOT NULL,
    Apellidos NVARCHAR(100) NOT NULL,
    FechaNacimiento DATE,
    DNI NVARCHAR(20) UNIQUE,
    Telefono NVARCHAR(20),
    Email NVARCHAR(100),
    FechaContratacion DATE DEFAULT GETDATE(),
    FOREIGN KEY (UsuarioID) REFERENCES Usuarios(UsuarioID)
);

-- Tabla Estudiantes
CREATE TABLE Estudiantes (
    EstudianteID INT IDENTITY(1,1) PRIMARY KEY,
    UsuarioID INT NOT NULL UNIQUE,
    Nombres NVARCHAR(100) NOT NULL,
    Apellidos NVARCHAR(100) NOT NULL,
    FechaNacimiento DATE,
    DNI NVARCHAR(20) UNIQUE,
    Telefono NVARCHAR(20),
    Email NVARCHAR(100),
    ApoderadoID INT,
    FechaIngreso DATE DEFAULT GETDATE(),
    FOREIGN KEY (UsuarioID) REFERENCES Usuarios(UsuarioID),
    FOREIGN KEY (ApoderadoID) REFERENCES Usuarios(UsuarioID)
);

-- Tabla Cursos
CREATE TABLE Cursos (
    CursoID INT IDENTITY(1,1) PRIMARY KEY,
    NombreCurso NVARCHAR(100) NOT NULL,
    NivelID INT NOT NULL,
    ParaleloID INT,
    MateriaID INT NOT NULL,
    DocenteID INT NOT NULL,
    PeriodoAcademicoID INT NOT NULL,
    FechaCreacion DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (NivelID) REFERENCES Niveles(NivelID),
    FOREIGN KEY (ParaleloID) REFERENCES Paralelos(ParaleloID),
    FOREIGN KEY (MateriaID) REFERENCES Materias(MateriaID),
    FOREIGN KEY (DocenteID) REFERENCES Docentes(DocenteID),
    FOREIGN KEY (PeriodoAcademicoID) REFERENCES PeriodosAcademicos(PeriodoAcademicoID)
);

-- Tabla Matriculas
CREATE TABLE Matriculas (
    MatriculaID INT IDENTITY(1,1) PRIMARY KEY,
    EstudianteID INT NOT NULL,
    CursoID INT NOT NULL,
    FechaMatricula DATE DEFAULT GETDATE(),
    Estado NVARCHAR(50) DEFAULT 'Activo',
    FOREIGN KEY (EstudianteID) REFERENCES Estudiantes(EstudianteID),
    FOREIGN KEY (CursoID) REFERENCES Cursos(CursoID)
);

-- Tabla Asistencias
CREATE TABLE Asistencias (
    AsistenciaID INT IDENTITY(1,1) PRIMARY KEY,
    EstudianteID INT NOT NULL,
    CursoID INT NOT NULL,
    Fecha DATE NOT NULL,
    Estado NVARCHAR(20) NOT NULL DEFAULT 'Presente',
    Observaciones NVARCHAR(255),
    FOREIGN KEY (EstudianteID) REFERENCES Estudiantes(EstudianteID),
    FOREIGN KEY (CursoID) REFERENCES Cursos(CursoID)
);

-- Tabla Calificaciones
CREATE TABLE Calificaciones (
    CalificacionID INT IDENTITY(1,1) PRIMARY KEY,
    EstudianteID INT NOT NULL,
    MateriaID INT NOT NULL,
    CursoID INT NOT NULL,
    BimestreTrimestre INT NOT NULL,
    Nota DECIMAL(4,2) NOT NULL,
    FechaRegistro DATE DEFAULT GETDATE(),
    FOREIGN KEY (EstudianteID) REFERENCES Estudiantes(EstudianteID),
    FOREIGN KEY (MateriaID) REFERENCES Materias(MateriaID),
    FOREIGN KEY (CursoID) REFERENCES Cursos(CursoID)
);

-- Tabla Horarios
CREATE TABLE Horarios (
    HorarioID INT IDENTITY(1,1) PRIMARY KEY,
    CursoID INT NOT NULL,
    DiaSemana NVARCHAR(20) NOT NULL,
    HoraInicio TIME NOT NULL,
    HoraFin TIME NOT NULL,
    Aula NVARCHAR(50),
    FOREIGN KEY (CursoID) REFERENCES Cursos(CursoID)
);

-- Tabla Observaciones
CREATE TABLE Observaciones (
    ObservacionID INT IDENTITY(1,1) PRIMARY KEY,
    EstudianteID INT NOT NULL,
    DocenteID INT NOT NULL,
    Fecha DATE DEFAULT GETDATE(),
    Tipo NVARCHAR(50) NOT NULL,
    Descripcion NTEXT NOT NULL,
    FOREIGN KEY (EstudianteID) REFERENCES Estudiantes(EstudianteID),
    FOREIGN KEY (DocenteID) REFERENCES Docentes(DocenteID)
);

-- Tabla Documentos
CREATE TABLE Documentos (
    DocumentoID INT IDENTITY(1,1) PRIMARY KEY,
    UsuarioID INT NOT NULL,
    NombreDocumento NVARCHAR(255) NOT NULL,
    TipoDocumento NVARCHAR(100),
    RutaArchivo NVARCHAR(255) NOT NULL,
    FechaSubida DATE DEFAULT GETDATE(),
    FOREIGN KEY (UsuarioID) REFERENCES Usuarios(UsuarioID)
);

-- Índices para mejorar el rendimiento
CREATE INDEX IX_Usuarios_Email ON Usuarios(Email);
CREATE INDEX IX_Usuarios_NombreUsuario ON Usuarios(NombreUsuario);
CREATE INDEX IX_Estudiantes_DNI ON Estudiantes(DNI);
CREATE INDEX IX_Docentes_DNI ON Docentes(DNI);
CREATE INDEX IX_Asistencias_Fecha ON Asistencias(Fecha);
CREATE INDEX IX_Calificaciones_BimestreTrimestre ON Calificaciones(BimestreTrimestre);
CREATE INDEX IX_Matriculas_Estado ON Matriculas(Estado);

