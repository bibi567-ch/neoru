"""
Script para probar la conexión a SQL Server
"""
import os
import sys
from dotenv import load_dotenv
import pyodbc
from sqlalchemy import create_engine, text

# Cargar variables de entorno
load_dotenv()

def test_pyodbc_connection():
    """Prueba la conexión directa con pyodbc"""
    print("=== Probando conexión directa con pyodbc ===")
    
    try:
        # Obtener la URL de la base de datos
        database_url = os.getenv('DATABASE_URL')
        if not database_url:
            print("❌ ERROR: No se encontró DATABASE_URL en las variables de entorno")
            return False
            
        print(f"URL de conexión: {database_url}")
        
        # Extraer información de la URL para pyodbc
        # Formato: mssql+pyodbc://usuario:contraseña@servidor/basededatos?driver=...
        if 'mssql+pyodbc://' in database_url:
            # Remover el prefijo mssql+pyodbc://
            url_parts = database_url.replace('mssql+pyodbc://', '')
            
            # Separar credenciales y servidor
            if '@' in url_parts:
                credentials, server_db = url_parts.split('@', 1)
                if ':' in credentials:
                    username, password = credentials.split(':', 1)
                else:
                    username = credentials
                    password = ''
                
                # Separar servidor y base de datos
                if '/' in server_db:
                    server, db_params = server_db.split('/', 1)
                    if '?' in db_params:
                        database, params = db_params.split('?', 1)
                    else:
                        database = db_params
                else:
                    server = server_db
                    database = 'master'
                
                # Construir cadena de conexión ODBC
                connection_string = f"""
                DRIVER={{ODBC Driver 17 for SQL Server}};
                SERVER={server};
                DATABASE={database};
                UID={username};
                PWD={password};
                Encrypt=no;
                TrustServerCertificate=yes;
                """
                
                print(f"Servidor: {server}")
                print(f"Base de datos: {database}")
                print(f"Usuario: {username}")
                print("Contraseña: [OCULTA]")
                
                # Intentar conexión
                conn = pyodbc.connect(connection_string)
                cursor = conn.cursor()
                cursor.execute("SELECT @@VERSION")
                version = cursor.fetchone()[0]
                print(f"✅ Conexión exitosa!")
                print(f"Versión de SQL Server: {version[:100]}...")
                
                cursor.close()
                conn.close()
                return True
                
    except Exception as e:
        print(f"❌ Error en conexión pyodbc: {str(e)}")
        return False

def test_sqlalchemy_connection():
    """Prueba la conexión con SQLAlchemy"""
    print("\n=== Probando conexión con SQLAlchemy ===")
    
    try:
        database_url = os.getenv('DATABASE_URL')
        if not database_url:
            print("❌ ERROR: No se encontró DATABASE_URL en las variables de entorno")
            return False
            
        # Crear engine de SQLAlchemy
        engine = create_engine(
            database_url,
            pool_pre_ping=True,
            pool_recycle=3600,
            connect_args={
                "timeout": 30,
                "autocommit": False,
                "fast_executemany": True
            }
        )
        
        # Probar conexión
        with engine.connect() as connection:
            result = connection.execute(text("SELECT @@VERSION"))
            version = result.fetchone()[0]
            print(f"✅ Conexión SQLAlchemy exitosa!")
            print(f"Versión de SQL Server: {version[:100]}...")
            
            # Probar una consulta simple
            result = connection.execute(text("SELECT GETDATE() as fecha_actual"))
            fecha = result.fetchone()[0]
            print(f"Fecha actual del servidor: {fecha}")
            
        return True
        
    except Exception as e:
        print(f"❌ Error en conexión SQLAlchemy: {str(e)}")
        return False

def list_available_drivers():
    """Lista los drivers ODBC disponibles"""
    print("\n=== Drivers ODBC disponibles ===")
    try:
        drivers = pyodbc.drivers()
        for driver in drivers:
            print(f"- {driver}")
        return True
    except Exception as e:
        print(f"❌ Error listando drivers: {str(e)}")
        return False

def main():
    print("🔍 DIAGNÓSTICO DE CONEXIÓN A SQL SERVER")
    print("=" * 50)
    
    # Verificar variables de entorno
    database_url = os.getenv('DATABASE_URL')
    if database_url:
        print(f"✅ DATABASE_URL encontrada")
    else:
        print("❌ DATABASE_URL no encontrada")
        print("Por favor, configura la variable DATABASE_URL en el archivo .env")
        return
    
    # Listar drivers disponibles
    list_available_drivers()
    
    # Probar conexiones
    pyodbc_ok = test_pyodbc_connection()
    sqlalchemy_ok = test_sqlalchemy_connection()
    
    print("\n" + "=" * 50)
    print("📊 RESUMEN DE PRUEBAS")
    print(f"pyodbc: {'✅ OK' if pyodbc_ok else '❌ FALLO'}")
    print(f"SQLAlchemy: {'✅ OK' if sqlalchemy_ok else '❌ FALLO'}")
    
    if pyodbc_ok and sqlalchemy_ok:
        print("\n🎉 ¡Todas las conexiones funcionan correctamente!")
        print("Tu aplicación Flask debería poder conectarse a SQL Server.")
    else:
        print("\n⚠️  Hay problemas con la conexión.")
        print("Revisa la configuración de DATABASE_URL en el archivo .env")

if __name__ == "__main__":
    main()

