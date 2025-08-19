# Configuración de la base de datos y extensiones
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from datetime import datetime

# Inicializar extensiones
db = SQLAlchemy()
migrate = Migrate()

def init_db(app):
    """Inicializar la base de datos con la aplicación Flask"""
    db.init_app(app)
    migrate.init_app(app, db)
    
    with app.app_context():
        # Importar todos los modelos para que SQLAlchemy los reconozca
        import import_models
        
        # Crear todas las tablas si no existen
        db.create_all()
        
        # Insertar datos iniciales si es necesario
        from models import Role, User, Institution
        try:
            if not Role.query.first():
                create_initial_data()
        except Exception as e:
            print(f"Error al verificar datos iniciales: {e}")
            create_initial_data()

def create_initial_data():
    """Crear datos iniciales en la base de datos"""
    from models import Role, User, Institution
    from werkzeug.security import generate_password_hash
    
    # Crear roles iniciales
    roles = [
        Role(nombre_rol='Administrador'),
        Role(nombre_rol='Docente'),
        Role(nombre_rol='Estudiante'),
        Role(nombre_rol='Apoderado')
    ]
    
    for role in roles:
        db.session.add(role)
    
    # Crear institución inicial
    institucion = Institution(
        nombre='Colegio Rural San José',
        direccion='Av. Principal 123, Pueblo Nuevo',
        telefono='555-0001',
        email='info@colegiosanjose.edu'
    )
    db.session.add(institucion)
    
    db.session.commit()
    
    # Crear usuario administrador inicial
    admin_role = Role.query.filter_by(nombre_rol='Administrador').first()
    admin_user = User(
        nombre_usuario='admin',
        contrasena_hash=generate_password_hash('admin123'),
        email='admin@colegio.edu',
        rol_id=admin_role.rol_id,
        activo=True
    )
    db.session.add(admin_user)
    db.session.commit()
    
    print("Datos iniciales creados exitosamente")

