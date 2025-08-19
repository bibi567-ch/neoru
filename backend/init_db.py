"""
Script para inicializar la base de datos con datos de ejemplo
"""
import os
import sys
from datetime import datetime, date
from dotenv import load_dotenv

# Agregar el directorio padre al path para importar los módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models import (
    Role, User, Institution, Level, Parallel, Subject, 
    AcademicPeriod, Teacher, Student, Course, Enrollment
)

def init_database():
    """Inicializar la base de datos con datos básicos"""
    print("🔄 Inicializando base de datos...")
    
    try:
        # Crear todas las tablas
        db.create_all()
        print("✅ Tablas creadas exitosamente")
        
        # Verificar si ya existen datos
        if Role.query.first():
            print("⚠️  La base de datos ya contiene datos. Saltando inicialización.")
            return
        
        # Crear roles básicos
        print("📝 Creando roles...")
        roles = [
            Role(nombre_rol='Administrador'),
            Role(nombre_rol='Director'),
            Role(nombre_rol='Docente'),
            Role(nombre_rol='Estudiante'),
            Role(nombre_rol='Apoderado')
        ]
        
        for role in roles:
            db.session.add(role)
        
        db.session.commit()
        print("✅ Roles creados")
        
        # Crear institución
        print("🏫 Creando institución...")
        institucion = Institution(
            nombre='Colegio San José',
            direccion='Av. Principal 123',
            telefono='555-0123',
            email='info@colegiosanjose.edu'
        )
        db.session.add(institucion)
        db.session.commit()
        print("✅ Institución creada")
        
        # Crear niveles educativos
        print("📚 Creando niveles educativos...")
        niveles = [
            Level(nombre_nivel='Inicial'),
            Level(nombre_nivel='Primaria'),
            Level(nombre_nivel='Secundaria')
        ]
        
        for nivel in niveles:
            db.session.add(nivel)
        
        db.session.commit()
        print("✅ Niveles educativos creados")
        
        # Crear paralelos
        print("📋 Creando paralelos...")
        paralelos = [
            Parallel(nombre_paralelo='A'),
            Parallel(nombre_paralelo='B'),
            Parallel(nombre_paralelo='C')
        ]
        
        for paralelo in paralelos:
            db.session.add(paralelo)
        
        db.session.commit()
        print("✅ Paralelos creados")
        
        # Crear materias
        print("📖 Creando materias...")
        materias = [
            Subject(nombre_materia='Matemáticas'),
            Subject(nombre_materia='Comunicación'),
            Subject(nombre_materia='Ciencias Naturales'),
            Subject(nombre_materia='Ciencias Sociales'),
            Subject(nombre_materia='Educación Física'),
            Subject(nombre_materia='Arte'),
            Subject(nombre_materia='Inglés')
        ]
        
        for materia in materias:
            db.session.add(materia)
        
        db.session.commit()
        print("✅ Materias creadas")
        
        # Crear período académico
        print("📅 Creando período académico...")
        periodo = AcademicPeriod(
            nombre_periodo='2024',
            fecha_inicio=date(2024, 3, 1),
            fecha_fin=date(2024, 12, 15),
            activo=True
        )
        db.session.add(periodo)
        db.session.commit()
        print("✅ Período académico creado")
        
        # Crear usuario administrador
        print("👤 Creando usuario administrador...")
        admin_role = Role.query.filter_by(nombre_rol='Administrador').first()
        admin_user = User(
            nombre_usuario='admin',
            email='admin@colegio.edu',
            rol_id=admin_role.rol_id
        )
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.commit()
        print("✅ Usuario administrador creado (usuario: admin, contraseña: admin123)")
        
        # Crear usuario docente de ejemplo
        print("👨‍🏫 Creando docente de ejemplo...")
        docente_role = Role.query.filter_by(nombre_rol='Docente').first()
        docente_user = User(
            nombre_usuario='profesor1',
            email='profesor1@colegio.edu',
            rol_id=docente_role.rol_id
        )
        docente_user.set_password('profesor123')
        db.session.add(docente_user)
        db.session.commit()
        
        # Crear perfil de docente
        docente = Teacher(
            usuario_id=docente_user.usuario_id,
            nombres='Juan Carlos',
            apellidos='Pérez García',
            fecha_nacimiento=date(1985, 5, 15),
            dni='12345678',
            telefono='555-0456',
            email='profesor1@colegio.edu',
            fecha_contratacion=date(2020, 3, 1)
        )
        db.session.add(docente)
        db.session.commit()
        print("✅ Docente de ejemplo creado")
        
        # Crear usuario estudiante de ejemplo
        print("👨‍🎓 Creando estudiante de ejemplo...")
        estudiante_role = Role.query.filter_by(nombre_rol='Estudiante').first()
        estudiante_user = User(
            nombre_usuario='estudiante1',
            email='estudiante1@colegio.edu',
            rol_id=estudiante_role.rol_id
        )
        estudiante_user.set_password('estudiante123')
        db.session.add(estudiante_user)
        db.session.commit()
        
        # Crear perfil de estudiante
        estudiante = Student(
            usuario_id=estudiante_user.usuario_id,
            nombres='María José',
            apellidos='González López',
            fecha_nacimiento=date(2010, 8, 20),
            dni='87654321',
            telefono='555-0789',
            email='estudiante1@colegio.edu',
            fecha_ingreso=date(2024, 3, 1)
        )
        db.session.add(estudiante)
        db.session.commit()
        print("✅ Estudiante de ejemplo creado")
        
        # Crear curso de ejemplo
        print("📚 Creando curso de ejemplo...")
        nivel_primaria = Level.query.filter_by(nombre_nivel='Primaria').first()
        paralelo_a = Parallel.query.filter_by(nombre_paralelo='A').first()
        materia_matematicas = Subject.query.filter_by(nombre_materia='Matemáticas').first()
        
        curso = Course(
            nombre_curso='Matemáticas 3° A',
            nivel_id=nivel_primaria.nivel_id,
            paralelo_id=paralelo_a.paralelo_id,
            materia_id=materia_matematicas.materia_id,
            docente_id=docente.docente_id,
            periodo_academico_id=periodo.periodo_academico_id
        )
        db.session.add(curso)
        db.session.commit()
        print("✅ Curso de ejemplo creado")
        
        # Matricular estudiante en el curso
        print("📝 Matriculando estudiante...")
        matricula = Enrollment(
            estudiante_id=estudiante.estudiante_id,
            curso_id=curso.curso_id,
            fecha_matricula=date(2024, 3, 1),
            estado='Activo'
        )
        db.session.add(matricula)
        db.session.commit()
        print("✅ Estudiante matriculado")
        
        print("\n🎉 ¡Base de datos inicializada exitosamente!")
        print("\n📋 CREDENCIALES DE ACCESO:")
        print("=" * 40)
        print("👤 Administrador:")
        print("   Usuario: admin")
        print("   Contraseña: admin123")
        print("\n👨‍🏫 Docente:")
        print("   Usuario: profesor1")
        print("   Contraseña: profesor123")
        print("\n👨‍🎓 Estudiante:")
        print("   Usuario: estudiante1")
        print("   Contraseña: estudiante123")
        print("=" * 40)
        
    except Exception as e:
        print(f"❌ Error inicializando base de datos: {str(e)}")
        db.session.rollback()
        raise

def reset_database():
    """Resetear completamente la base de datos"""
    print("⚠️  RESETEAR BASE DE DATOS")
    confirm = input("¿Estás seguro de que quieres eliminar todos los datos? (escriba 'SI' para confirmar): ")
    
    if confirm == 'SI':
        print("🗑️  Eliminando todas las tablas...")
        db.drop_all()
        print("✅ Tablas eliminadas")
        
        print("🔄 Recreando base de datos...")
        init_database()
    else:
        print("❌ Operación cancelada")

def main():
    """Función principal"""
    load_dotenv()
    
    # Crear aplicación Flask
    app = create_app()
    
    with app.app_context():
        if len(sys.argv) > 1 and sys.argv[1] == '--reset':
            reset_database()
        else:
            init_database()

if __name__ == "__main__":
    main()

