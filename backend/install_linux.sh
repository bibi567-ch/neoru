#!/bin/bash

echo "========================================"
echo "INSTALACION AUTOMATIZADA SQL SERVER"
echo "Sistema de Gestion de Colegio"
echo "========================================"
echo

# Verificar si se ejecuta como root para instalaciones del sistema
if [[ $EUID -eq 0 ]]; then
   echo "ADVERTENCIA: Ejecutándose como root"
   echo "Algunas operaciones se realizarán a nivel de sistema"
fi

echo
echo "[1/6] Verificando Python..."
if command -v python3 &> /dev/null; then
    echo "✓ Python encontrado: $(python3 --version)"
else
    echo "✗ Python no encontrado"
    echo "Instalando Python..."
    sudo apt update
    sudo apt install -y python3 python3-pip python3-venv
fi

echo
echo "[2/6] Instalando drivers ODBC..."
echo "Agregando repositorio de Microsoft..."
curl https://packages.microsoft.com/keys/microsoft.asc | sudo apt-key add -
curl https://packages.microsoft.com/config/ubuntu/$(lsb_release -rs)/prod.list | sudo tee /etc/apt/sources.list.d/msprod.list

echo "Actualizando paquetes..."
sudo apt update

echo "Instalando ODBC Driver 17 for SQL Server..."
sudo ACCEPT_EULA=Y apt-get install -y msodbcsql17 unixodbc-dev

echo
echo "[3/6] Verificando drivers ODBC..."
if odbcinst -q -d | grep -q "ODBC Driver 17 for SQL Server"; then
    echo "✓ ODBC Driver instalado correctamente"
else
    echo "✗ Error en la instalación del driver ODBC"
    exit 1
fi

echo
echo "[4/6] Configurando entorno Python..."
if [ ! -d "venv" ]; then
    echo "Creando entorno virtual..."
    python3 -m venv venv
fi

echo "Activando entorno virtual..."
source venv/bin/activate

echo "Instalando dependencias..."
pip install -r requirements.txt

echo
echo "[5/6] Configurando base de datos..."
echo "Creando archivo .env..."
cat > .env << EOF
# Configuración básica
FLASK_APP=app.py
FLASK_ENV=development

# Configuración de base de datos (SQL Server)
DATABASE_URL=mssql+pyodbc://sa:12345@EVACHINO:1433/CollegeManagement?driver=ODBC+Driver+17+for+SQL+Server&Encrypt=no&TrustServerCertificate=yes&timeout=120

# Configuración de seguridad
SECRET_KEY=tu_clave_secreta_muy_segura
JWT_SECRET_KEY=tu_jwt_secret_key

# Configuración CORS
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
EOF

echo
echo "[6/6] Probando conexión..."
python test_connection.py

echo
echo "========================================"
echo "INSTALACION COMPLETADA"
echo "========================================"
echo
echo "Para inicializar la base de datos:"
echo "  source venv/bin/activate"
echo "  python init_db.py"
echo
echo "Para ejecutar la aplicación:"
echo "  source venv/bin/activate"
echo "  python app.py"
echo
echo "La aplicación estará disponible en:"
echo "  http://localhost:5000"
echo

