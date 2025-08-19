# Modelos SQLAlchemy para el sistema de gestión de colegio
from app import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class Institution(db.Model):
    """Modelo para las instituciones educativas"""
    __tablename__ = 'instituciones'
    
    institucion_id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(255), nullable=False)
    direccion = db.Column(db.String(255))
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100))
    
    def to_dict(self):
        return {
            'institucion_id': self.institucion_id,
            'nombre': self.nombre,
            'direccion': self.direccion,
            'telefono': self.telefono,
            'email': self.email
        }

class Role(db.Model):
    """Modelo para los roles de usuario"""
    __tablename__ = 'roles'
    
    rol_id = db.Column(db.Integer, primary_key=True)
    nombre_rol = db.Column(db.String(50), nullable=False, unique=True)
    
    # Relaciones
    usuarios = db.relationship('User', backref='role', lazy=True)
    
    def to_dict(self):
        return {
            'rol_id': self.rol_id,
            'nombre_rol': self.nombre_rol
        }

class User(db.Model):
    """Modelo para los usuarios del sistema"""
    __tablename__ = 'usuarios'
    
    usuario_id = db.Column(db.Integer, primary_key=True)
    nombre_usuario = db.Column(db.String(50), nullable=False, unique=True)
    contrasena_hash = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.rol_id'), nullable=False)
    activo = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relaciones
    docente = db.relationship('Teacher', backref='usuario', uselist=False)
    estudiante = db.relationship('Student', backref='usuario', uselist=False, foreign_keys='Student.usuario_id')
    documentos = db.relationship('Document', backref='usuario', lazy=True)
    
    def set_password(self, password):
        """Establecer la contraseña del usuario"""
        self.contrasena_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verificar la contraseña del usuario"""
        return check_password_hash(self.contrasena_hash, password)
    
    def to_dict(self):
        return {
            'usuario_id': self.usuario_id,
            'nombre_usuario': self.nombre_usuario,
            'email': self.email,
            'rol_id': self.rol_id,
            'rol': self.role.nombre_rol if self.role else None,
            'activo': self.activo,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }

class Level(db.Model):
    """Modelo para los niveles educativos"""
    __tablename__ = 'niveles'
    
    nivel_id = db.Column(db.Integer, primary_key=True)
    nombre_nivel = db.Column(db.String(50), nullable=False, unique=True)
    
    # Relaciones
    cursos = db.relationship('Course', backref='nivel', lazy=True)
    
    def to_dict(self):
        return {
            'nivel_id': self.nivel_id,
            'nombre_nivel': self.nombre_nivel
        }

class Parallel(db.Model):
    """Modelo para los paralelos"""
    __tablename__ = 'paralelos'
    
    paralelo_id = db.Column(db.Integer, primary_key=True)
    nombre_paralelo = db.Column(db.String(50), nullable=False, unique=True)
    
    # Relaciones
    cursos = db.relationship('Course', backref='paralelo', lazy=True)
    
    def to_dict(self):
        return {
            'paralelo_id': self.paralelo_id,
            'nombre_paralelo': self.nombre_paralelo
        }

class Subject(db.Model):
    """Modelo para las materias"""
    __tablename__ = 'materias'
    
    materia_id = db.Column(db.Integer, primary_key=True)
    nombre_materia = db.Column(db.String(100), nullable=False, unique=True)
    
    # Relaciones
    cursos = db.relationship('Course', backref='materia', lazy=True)
    calificaciones = db.relationship('Grade', backref='materia', lazy=True)
    
    def to_dict(self):
        return {
            'materia_id': self.materia_id,
            'nombre_materia': self.nombre_materia
        }

class AcademicPeriod(db.Model):
    """Modelo para los períodos académicos"""
    __tablename__ = 'periodos_academicos'
    
    periodo_academico_id = db.Column(db.Integer, primary_key=True)
    nombre_periodo = db.Column(db.String(100), nullable=False)
    fecha_inicio = db.Column(db.Date, nullable=False)
    fecha_fin = db.Column(db.Date, nullable=False)
    activo = db.Column(db.Boolean, default=True)
    
    # Relaciones
    cursos = db.relationship('Course', backref='periodo_academico', lazy=True)
    
    def to_dict(self):
        return {
            'periodo_academico_id': self.periodo_academico_id,
            'nombre_periodo': self.nombre_periodo,
            'fecha_inicio': self.fecha_inicio.isoformat() if self.fecha_inicio else None,
            'fecha_fin': self.fecha_fin.isoformat() if self.fecha_fin else None,
            'activo': self.activo
        }

class Teacher(db.Model):
    """Modelo para los docentes"""
    __tablename__ = 'docentes'
    
    docente_id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.usuario_id'), nullable=False, unique=True)
    nombres = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    fecha_nacimiento = db.Column(db.Date)
    dni = db.Column(db.String(20), unique=True)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100))
    fecha_contratacion = db.Column(db.Date, default=datetime.utcnow)
    
    # Relaciones
    cursos = db.relationship('Course', backref='docente', lazy=True)
    observaciones = db.relationship('Observation', backref='docente', lazy=True)
    
    def to_dict(self):
        return {
            'docente_id': self.docente_id,
            'usuario_id': self.usuario_id,
            'nombres': self.nombres,
            'apellidos': self.apellidos,
            'nombre_completo': f"{self.nombres} {self.apellidos}",
            'fecha_nacimiento': self.fecha_nacimiento.isoformat() if self.fecha_nacimiento else None,
            'dni': self.dni,
            'telefono': self.telefono,
            'email': self.email,
            'fecha_contratacion': self.fecha_contratacion.isoformat() if self.fecha_contratacion else None
        }

class Student(db.Model):
    """Modelo para los estudiantes"""
    __tablename__ = 'estudiantes'
    
    estudiante_id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.usuario_id'), nullable=False, unique=True)
    nombres = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    fecha_nacimiento = db.Column(db.Date)
    dni = db.Column(db.String(20), unique=True)
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(100))
    apoderado_id = db.Column(db.Integer, db.ForeignKey('usuarios.usuario_id'))
    fecha_ingreso = db.Column(db.Date, default=datetime.utcnow)
    
    # Relaciones
    apoderado = db.relationship('User', foreign_keys=[apoderado_id])
    matriculas = db.relationship('Enrollment', backref='estudiante', lazy=True)
    asistencias = db.relationship('Attendance', backref='estudiante', lazy=True)
    calificaciones = db.relationship('Grade', backref='estudiante', lazy=True)
    observaciones = db.relationship('Observation', backref='estudiante', lazy=True)
    
    def to_dict(self):
        return {
            'estudiante_id': self.estudiante_id,
            'usuario_id': self.usuario_id,
            'nombres': self.nombres,
            'apellidos': self.apellidos,
            'nombre_completo': f"{self.nombres} {self.apellidos}",
            'fecha_nacimiento': self.fecha_nacimiento.isoformat() if self.fecha_nacimiento else None,
            'dni': self.dni,
            'telefono': self.telefono,
            'email': self.email,
            'apoderado_id': self.apoderado_id,
            'fecha_ingreso': self.fecha_ingreso.isoformat() if self.fecha_ingreso else None
        }

class Course(db.Model):
    """Modelo para los cursos"""
    __tablename__ = 'cursos'
    
    curso_id = db.Column(db.Integer, primary_key=True)
    nombre_curso = db.Column(db.String(100), nullable=False)
    nivel_id = db.Column(db.Integer, db.ForeignKey('niveles.nivel_id'), nullable=False)
    paralelo_id = db.Column(db.Integer, db.ForeignKey('paralelos.paralelo_id'))
    materia_id = db.Column(db.Integer, db.ForeignKey('materias.materia_id'), nullable=False)
    docente_id = db.Column(db.Integer, db.ForeignKey('docentes.docente_id'), nullable=False)
    periodo_academico_id = db.Column(db.Integer, db.ForeignKey('periodos_academicos.periodo_academico_id'), nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relaciones
    matriculas = db.relationship('Enrollment', backref='curso', lazy=True)
    asistencias = db.relationship('Attendance', backref='curso', lazy=True)
    calificaciones = db.relationship('Grade', backref='curso', lazy=True)
    horarios = db.relationship('Schedule', backref='curso', lazy=True)
    
    def to_dict(self):
        return {
            'curso_id': self.curso_id,
            'nombre_curso': self.nombre_curso,
            'nivel_id': self.nivel_id,
            'nivel': self.nivel.nombre_nivel if self.nivel else None,
            'paralelo_id': self.paralelo_id,
            'paralelo': self.paralelo.nombre_paralelo if self.paralelo else None,
            'materia_id': self.materia_id,
            'materia': self.materia.nombre_materia if self.materia else None,
            'docente_id': self.docente_id,
            'docente': self.docente.to_dict() if self.docente else None,
            'periodo_academico_id': self.periodo_academico_id,
            'periodo_academico': self.periodo_academico.nombre_periodo if self.periodo_academico else None,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None
        }

class Enrollment(db.Model):
    """Modelo para las matrículas"""
    __tablename__ = 'matriculas'
    
    matricula_id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.estudiante_id'), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.curso_id'), nullable=False)
    fecha_matricula = db.Column(db.Date, default=datetime.utcnow)
    estado = db.Column(db.String(50), default='Activo')
    
    def to_dict(self):
        return {
            'matricula_id': self.matricula_id,
            'estudiante_id': self.estudiante_id,
            'estudiante': self.estudiante.to_dict() if self.estudiante else None,
            'curso_id': self.curso_id,
            'curso': self.curso.to_dict() if self.curso else None,
            'fecha_matricula': self.fecha_matricula.isoformat() if self.fecha_matricula else None,
            'estado': self.estado
        }

class Attendance(db.Model):
    """Modelo para las asistencias"""
    __tablename__ = 'asistencias'
    
    asistencia_id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.estudiante_id'), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.curso_id'), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    estado = db.Column(db.String(20), nullable=False, default='Presente')
    observaciones = db.Column(db.String(255))
    
    def to_dict(self):
        return {
            'asistencia_id': self.asistencia_id,
            'estudiante_id': self.estudiante_id,
            'estudiante': self.estudiante.to_dict() if self.estudiante else None,
            'curso_id': self.curso_id,
            'curso': self.curso.to_dict() if self.curso else None,
            'fecha': self.fecha.isoformat() if self.fecha else None,
            'estado': self.estado,
            'observaciones': self.observaciones
        }

class Grade(db.Model):
    """Modelo para las calificaciones"""
    __tablename__ = 'calificaciones'
    
    calificacion_id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.estudiante_id'), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey('materias.materia_id'), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.curso_id'), nullable=False)
    bimestre_trimestre = db.Column(db.Integer, nullable=False)
    nota = db.Column(db.Numeric(4, 2), nullable=False)
    fecha_registro = db.Column(db.Date, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'calificacion_id': self.calificacion_id,
            'estudiante_id': self.estudiante_id,
            'estudiante': self.estudiante.to_dict() if self.estudiante else None,
            'materia_id': self.materia_id,
            'materia': self.materia.nombre_materia if self.materia else None,
            'curso_id': self.curso_id,
            'curso': self.curso.to_dict() if self.curso else None,
            'bimestre_trimestre': self.bimestre_trimestre,
            'nota': float(self.nota) if self.nota else None,
            'fecha_registro': self.fecha_registro.isoformat() if self.fecha_registro else None
        }

class Schedule(db.Model):
    """Modelo para los horarios"""
    __tablename__ = 'horarios'
    
    horario_id = db.Column(db.Integer, primary_key=True)
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.curso_id'), nullable=False)
    dia_semana = db.Column(db.String(20), nullable=False)
    hora_inicio = db.Column(db.Time, nullable=False)
    hora_fin = db.Column(db.Time, nullable=False)
    aula = db.Column(db.String(50))
    
    def to_dict(self):
        return {
            'horario_id': self.horario_id,
            'curso_id': self.curso_id,
            'curso': self.curso.to_dict() if self.curso else None,
            'dia_semana': self.dia_semana,
            'hora_inicio': self.hora_inicio.strftime('%H:%M') if self.hora_inicio else None,
            'hora_fin': self.hora_fin.strftime('%H:%M') if self.hora_fin else None,
            'aula': self.aula
        }

class Observation(db.Model):
    """Modelo para las observaciones"""
    __tablename__ = 'observaciones'
    
    observacion_id = db.Column(db.Integer, primary_key=True)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.estudiante_id'), nullable=False)
    docente_id = db.Column(db.Integer, db.ForeignKey('docentes.docente_id'), nullable=False)
    fecha = db.Column(db.Date, default=datetime.utcnow)
    tipo = db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    
    def to_dict(self):
        return {
            'observacion_id': self.observacion_id,
            'estudiante_id': self.estudiante_id,
            'estudiante': self.estudiante.to_dict() if self.estudiante else None,
            'docente_id': self.docente_id,
            'docente': self.docente.to_dict() if self.docente else None,
            'fecha': self.fecha.isoformat() if self.fecha else None,
            'tipo': self.tipo,
            'descripcion': self.descripcion
        }

class Document(db.Model):
    """Modelo para los documentos"""
    __tablename__ = 'documentos'
    
    documento_id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.usuario_id'), nullable=False)
    nombre_documento = db.Column(db.String(255), nullable=False)
    tipo_documento = db.Column(db.String(100))
    ruta_archivo = db.Column(db.String(255), nullable=False)
    fecha_subida = db.Column(db.Date, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'documento_id': self.documento_id,
            'usuario_id': self.usuario_id,
            'nombre_documento': self.nombre_documento,
            'tipo_documento': self.tipo_documento,
            'ruta_archivo': self.ruta_archivo,
            'fecha_subida': self.fecha_subida.isoformat() if self.fecha_subida else None
        }

