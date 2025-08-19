# Guía de Instalación y Configuración
## Sistema de Gestión de Colegio

### Información de Despliegue

**Frontend Desplegado**: https://zpfwjlva.manus.space
**Backend Local**: http://localhost:5000 (para desarrollo)

### Credenciales de Acceso
- **Usuario**: admin
- **Contraseña**: admin123
- **Rol**: Administrador

### Instalación Local

#### Requisitos Previos
- Python 3.11+
- Node.js 20.18.0+
- Git

#### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone <repository-url>
cd college_management
```

2. **Configurar Backend**
```bash
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

3. **Configurar Frontend**
```bash
cd ../frontend
npm install
npm run dev
```

### Estructura de Archivos
```
college_management/
├── backend/                 # API Flask
├── frontend/               # Aplicación React
├── sql/                   # Scripts de base de datos
├── DOCUMENTACION_TECNICA.md
├── MANUAL_USUARIO.md
└── GUIA_INSTALACION.md
```

### URLs de Acceso
- **Frontend Producción**: https://zpfwjlva.manus.space
- **Frontend Desarrollo**: http://localhost:5173
- **Backend Desarrollo**: http://localhost:5000

### Soporte
Para soporte técnico, consulte la documentación técnica completa o contacte al equipo de desarrollo.

