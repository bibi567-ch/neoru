import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Configuración básica
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    
    # Configuración de base de datos
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración CORS
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', 'http://localhost:5173').split(',')
    
    # Configuración SQL Server optimizada
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 3600,
        "pool_size": 10,
        "max_overflow": 20,
        "connect_args": {
            "timeout": 30,
            "autocommit": False,  # Cambiado a False para mejor control de transacciones
            "check_same_thread": False,
            "fast_executemany": True  # Optimización para SQL Server
        }
    }

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_ECHO = True  # Para ver las consultas SQL en desarrollo
    CORS_ORIGINS = ['http://localhost:5173', 'http://127.0.0.1:5173']

class ProductionConfig(Config):
    DEBUG = False
    SQLALCHEMY_ECHO = False
    CORS_ORIGINS = ['https://tudominio.com']
    
    # Configuración más estricta para producción
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 1800,  # Reciclar conexiones más frecuentemente
        "pool_size": 5,
        "max_overflow": 10,
        "connect_args": {
            "timeout": 20,
            "autocommit": False,
            "fast_executemany": True
        }
    }

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    CORS_ORIGINS = ['*']

# Diccionario de configuraciones
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

