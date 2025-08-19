import os
from dotenv import load_dotenv
from config import config

# Cargar variables de entorno
load_dotenv(os.path.join(os.path.dirname(__file__), '.env')

# Verificar configuración
env = os.getenv('FLASK_ENV', 'development')
print(f"\nConfiguración para entorno: {env}")
print("DATABASE_URL:", config[env].SQLALCHEMY_DATABASE_URI)
print("CORS_ORIGINS:", config[env].CORS_ORIGINS)
print("SECRET_KEY definida:", bool(config[env].SECRET_KEY))