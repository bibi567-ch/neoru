from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import config
import os
from dotenv import load_dotenv

# Cargar variables de entorno
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)

# Inicializar extensiones (¡ESTAS LÍNEAS FALTAN!)
db = SQLAlchemy()  # <-- Definir db aquí
jwt = JWTManager()  # <-- Definir jwt aquí
migrate = Migrate()  # <-- Definir migrate aquí

# ... resto del código ...

def create_app(config_name=None):
    """Factory para crear la aplicación Flask"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development').lower()  # Asegura minúsculas
    
    app = Flask(__name__)
    
    # Verificar configuración antes de cargarla
    if config_name not in config:
        print("Configuraciones disponibles:", list(config.keys()))  # Debug
        raise ValueError(f"Configuración '{config_name}' no encontrada. Opciones: {list(config.keys())}")
    
    app.config.from_object(config[config_name])
    
    # Validación EXPLÍCITA de la configuración de la base de datos
    if not app.config.get('SQLALCHEMY_DATABASE_URI'):
        # Intento alternativo de cargar la URL directamente
        db_url = os.getenv('DATABASE_URL')
        if db_url:
            app.config['SQLALCHEMY_DATABASE_URI'] = db_url
        else:
            raise ValueError(
                "No se encontró SQLALCHEMY_DATABASE_URI en la configuración "
                "ni DATABASE_URL en las variables de entorno"
            )
    
    # Resto del código ORIGINAL (sin cambios)
    CORS(app, resources={
        r"/api/*": {
            "origins": app.config['CORS_ORIGINS'],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    
    # Registrar blueprints
    register_blueprints(app)
    
    # Ruta de prueba
    @app.route('/')
    def index():
        return jsonify({
            'message': 'API del Sistema de Gestión de Colegio',
            'version': '1.0.0',
            'status': 'active',
            'environment': config_name
        })
    
    # Manejo de errores
    register_error_handlers(app, jwt)
    
    return app

def register_blueprints(app):
    """Registrar todos los blueprints de la aplicación"""
    from routes.auth import auth_bp
    from routes.users import users_bp
    from routes.students import students_bp
    from routes.teachers import teachers_bp
    from routes.courses import courses_bp
    from routes.grades import grades_bp
    from routes.attendance import attendance_bp
    from routes.reports import reports_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(students_bp, url_prefix='/api/students')
    app.register_blueprint(teachers_bp, url_prefix='/api/teachers')
    app.register_blueprint(courses_bp, url_prefix='/api/courses')
    app.register_blueprint(grades_bp, url_prefix='/api/grades')
    app.register_blueprint(attendance_bp, url_prefix='/api/attendance')
    app.register_blueprint(reports_bp, url_prefix='/api/reports')

def register_error_handlers(app, jwt):
    """Registrar manejadores de errores"""
    
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Recurso no encontrado'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Error interno del servidor'}), 500
    
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({'error': 'Token expirado'}), 401
    
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({'error': 'Token inválido'}), 401
    
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({'error': 'Token de autorización requerido'}), 401

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=app.config['DEBUG'])