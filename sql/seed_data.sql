-- Script para insertar datos de prueba en la base de datos ColegioRural
-- Ejecutar después de crear las tablas

-- Insertar datos en la tabla Instituciones
INSERT INTO Instituciones (Nombre, Direccion, Telefono, Email) VALUES
('Colegio Rural San José', 'Av. Principal 123, Pueblo Nuevo', '555-0001', 'info@colegiosanjose.edu'),
('Sede Norte', 'Calle Norte 456, Barrio Norte', '555-0002', 'norte@colegiosanjose.edu');

-- Insertar datos en la tabla Roles
INSERT INTO Roles (NombreRol) VALUES
('Administrador'),
('Docente'),
('Estudiante'),
('Apoderado');

-- Insertar datos en la tabla Usuarios
INSERT INTO Usuarios (NombreUsuario, ContrasenaHash, Email, RolID) VALUES
('admin', 'pbkdf2:sha256:260000$salt$hash', 'admin@colegio.edu', 1),
('docente1', 'pbkdf2:sha256:260000$salt$hash', 'maria.garcia@colegio.edu', 2),
('docente2', 'pbkdf2:sha256:260000$salt$hash', 'juan.perez@colegio.edu', 2),
('estudiante1', 'pbkdf2:sha256:260000$salt$hash', 'ana.lopez@estudiante.edu', 3),
('estudiante2', 'pbkdf2:sha256:260000$salt$hash', 'carlos.martinez@estudiante.edu', 3),
('apoderado1', 'pbkdf2:sha256:260000$salt$hash', 'padre.lopez@gmail.com', 4),
('apoderado2', 'pbkdf2:sha256:260000$salt$hash', 'madre.martinez@gmail.com', 4);

-- Insertar datos en la tabla Niveles
INSERT INTO Niveles (NombreNivel) VALUES
('Primero de Primaria'),
('Segundo de Primaria'),
('Tercero de Primaria'),
('Cuarto de Primaria'),
('Quinto de Primaria'),
('Sexto de Primaria'),
('Primero de Secundaria'),
('Segundo de Secundaria'),
('Tercero de Secundaria'),
('Cuarto de Secundaria'),
('Quinto de Secundaria');

-- Insertar datos en la tabla Paralelos
INSERT INTO Paralelos (NombreParalelo) VALUES
('A'),
('B'),
('C');

-- Insertar datos en la tabla Materias
INSERT INTO Materias (NombreMateria) VALUES
('Matemáticas'),
('Lenguaje y Literatura'),
('Ciencias Naturales'),
('Ciencias Sociales'),
('Educación Física'),
('Arte y Cultura'),
('Inglés'),
('Computación'),
('Religión'),
('Música');

-- Insertar datos en la tabla PeriodosAcademicos
INSERT INTO PeriodosAcademicos (NombrePeriodo, FechaInicio, FechaFin, Activo) VALUES
('Año Escolar 2024', '2024-03-01', '2024-12-15', 1),
('Año Escolar 2025', '2025-03-01', '2025-12-15', 0);

-- Insertar datos en la tabla Docentes
INSERT INTO Docentes (UsuarioID, Nombres, Apellidos, FechaNacimiento, DNI, Telefono, Email) VALUES
(2, 'María Elena', 'García Rodríguez', '1985-06-15', '12345678', '555-1001', 'maria.garcia@colegio.edu'),
(3, 'Juan Carlos', 'Pérez Mendoza', '1980-03-22', '87654321', '555-1002', 'juan.perez@colegio.edu');

-- Insertar datos en la tabla Estudiantes
INSERT INTO Estudiantes (UsuarioID, Nombres, Apellidos, FechaNacimiento, DNI, Telefono, Email, ApoderadoID) VALUES
(4, 'Ana Sofía', 'López Vargas', '2010-09-12', '11111111', '555-2001', 'ana.lopez@estudiante.edu', 6),
(5, 'Carlos Andrés', 'Martínez Silva', '2009-11-08', '22222222', '555-2002', 'carlos.martinez@estudiante.edu', 7);

-- Insertar datos en la tabla Cursos
INSERT INTO Cursos (NombreCurso, NivelID, ParaleloID, MateriaID, DocenteID, PeriodoAcademicoID) VALUES
('Matemáticas 5to A', 5, 1, 1, 1, 1),
('Lenguaje 5to A', 5, 1, 2, 2, 1),
('Matemáticas 6to B', 6, 2, 1, 1, 1),
('Ciencias Naturales 5to A', 5, 1, 3, 2, 1);

-- Insertar datos en la tabla Matriculas
INSERT INTO Matriculas (EstudianteID, CursoID, Estado) VALUES
(1, 1, 'Activo'),
(1, 2, 'Activo'),
(1, 4, 'Activo'),
(2, 3, 'Activo');

-- Insertar datos en la tabla Asistencias
INSERT INTO Asistencias (EstudianteID, CursoID, Fecha, Estado) VALUES
(1, 1, '2024-03-15', 'Presente'),
(1, 1, '2024-03-16', 'Presente'),
(1, 1, '2024-03-17', 'Ausente'),
(1, 2, '2024-03-15', 'Presente'),
(2, 3, '2024-03-15', 'Presente'),
(2, 3, '2024-03-16', 'Tardanza');

-- Insertar datos en la tabla Calificaciones
INSERT INTO Calificaciones (EstudianteID, MateriaID, CursoID, BimestreTrimestre, Nota) VALUES
(1, 1, 1, 1, 18.5),
(1, 2, 2, 1, 17.0),
(1, 3, 4, 1, 19.0),
(2, 1, 3, 1, 16.5);

-- Insertar datos en la tabla Horarios
INSERT INTO Horarios (CursoID, DiaSemana, HoraInicio, HoraFin, Aula) VALUES
(1, 'Lunes', '08:00', '09:30', 'Aula 101'),
(1, 'Miércoles', '08:00', '09:30', 'Aula 101'),
(1, 'Viernes', '08:00', '09:30', 'Aula 101'),
(2, 'Martes', '09:45', '11:15', 'Aula 102'),
(2, 'Jueves', '09:45', '11:15', 'Aula 102'),
(3, 'Lunes', '11:30', '13:00', 'Aula 103'),
(4, 'Miércoles', '14:00', '15:30', 'Laboratorio');

-- Insertar datos en la tabla Observaciones
INSERT INTO Observaciones (EstudianteID, DocenteID, Tipo, Descripcion) VALUES
(1, 1, 'Académica', 'Excelente participación en clase de matemáticas'),
(1, 2, 'Conducta', 'Muy colaborativo con sus compañeros'),
(2, 1, 'Académica', 'Necesita refuerzo en operaciones básicas');

-- Insertar datos en la tabla Documentos
INSERT INTO Documentos (UsuarioID, NombreDocumento, TipoDocumento, RutaArchivo) VALUES
(4, 'Certificado de Nacimiento Ana López', 'Certificado', '/documentos/estudiantes/ana_lopez_certificado.pdf'),
(5, 'Certificado de Nacimiento Carlos Martínez', 'Certificado', '/documentos/estudiantes/carlos_martinez_certificado.pdf'),
(2, 'Título Profesional María García', 'Título', '/documentos/docentes/maria_garcia_titulo.pdf');

