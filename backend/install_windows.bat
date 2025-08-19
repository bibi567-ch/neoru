@echo off
echo ========================================
echo INSTALACION AUTOMATIZADA SQL SERVER
echo Sistema de Gestion de Colegio
echo ========================================
echo.

REM Verificar si se ejecuta como administrador
net session >nul 2>&1
if %errorLevel% == 0 (
    echo Ejecutandose como administrador...
) else (
    echo ERROR: Este script debe ejecutarse como administrador
    echo Haga clic derecho en el archivo y seleccione "Ejecutar como administrador"
    pause
    exit /b 1
)

echo.
echo [1/6] Verificando Python...
python --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ Python encontrado
) else (
    echo ✗ Python no encontrado
    echo Por favor instale Python 3.8+ desde https://python.org
    pause
    exit /b 1
)

echo.
echo [2/6] Verificando SQL Server...
sc query MSSQLSERVER >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ SQL Server encontrado
) else (
    echo ✗ SQL Server no encontrado
    echo Por favor instale SQL Server desde https://www.microsoft.com/sql-server
    pause
    exit /b 1
)

echo.
echo [3/6] Descargando e instalando ODBC Driver...
if not exist "%temp%\msodbcsql.msi" (
    echo Descargando ODBC Driver 17 for SQL Server...
    powershell -Command "Invoke-WebRequest -Uri 'https://go.microsoft.com/fwlink/?linkid=2249006' -OutFile '%temp%\msodbcsql.msi'"
)

echo Instalando ODBC Driver...
msiexec /i "%temp%\msodbcsql.msi" /quiet /norestart IACCEPTMSODBCSQLLICENSETERMS=YES

echo.
echo [4/6] Configurando entorno Python...
if not exist "venv" (
    echo Creando entorno virtual...
    python -m venv venv
)

echo Activando entorno virtual...
call venv\Scripts\activate.bat

echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo [5/6] Configurando base de datos...
echo Creando archivo .env...
(
echo # Configuracion basica
echo FLASK_APP=app.py
echo FLASK_ENV=development
echo.
echo # Configuracion de base de datos ^(SQL Server^)
echo DATABASE_URL=mssql+pyodbc://sa:12345@EVACHINO:1433/CollegeManagement?driver=ODBC+Driver+17+for+SQL+Server^&Encrypt=no^&TrustServerCertificate=yes^&timeout=120
echo.
echo # Configuracion de seguridad
echo SECRET_KEY=tu_clave_secreta_muy_segura
echo JWT_SECRET_KEY=tu_jwt_secret_key
echo.
echo # Configuracion CORS
echo CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
) > .env

echo.
echo [6/6] Probando conexion...
python test_connection.py

echo.
echo ========================================
echo INSTALACION COMPLETADA
echo ========================================
echo.
echo Para inicializar la base de datos:
echo   python init_db.py
echo.
echo Para ejecutar la aplicacion:
echo   python app.py
echo.
echo La aplicacion estara disponible en:
echo   http://localhost:5000
echo.
pause

