# Manual de Usuario - Sistema de Gestión de Colegio

## Bienvenido al Sistema de Gestión de Colegio

Este manual le ayudará a utilizar todas las funcionalidades del sistema de manera eficiente y segura.

## Índice
1. [Primeros Pasos](#primeros-pasos)
2. [Navegación del Sistema](#navegación-del-sistema)
3. [Roles y Permisos](#roles-y-permisos)
4. [Funcionalidades por Rol](#funcionalidades-por-rol)
5. [Preguntas Frecuentes](#preguntas-frecuentes)
6. [Soporte Técnico](#soporte-técnico)

## Primeros Pasos

### Acceso al Sistema

1. **Abrir el navegador web** (Chrome, Firefox, Safari, Edge)
2. **Ingresar la dirección** del sistema proporcionada por su institución
3. **Introducir sus credenciales**:
   - Usuario o Email
   - Contraseña
4. **Hacer clic en "Iniciar Sesión"**

### Credenciales por Defecto (Solo Administrador)
- **Usuario**: admin
- **Contraseña**: admin123

> **Importante**: Cambie su contraseña después del primer acceso por seguridad.

### Recuperación de Contraseña
Si olvidó su contraseña:
1. Contacte al administrador del sistema
2. Proporcione su nombre de usuario o email
3. El administrador le asignará una nueva contraseña temporal

## Navegación del Sistema

### Elementos de la Interfaz

#### Barra Superior (Header)
- **Logo del colegio**: Enlace al dashboard principal
- **Información del usuario**: Muestra su nombre y rol
- **Menú de usuario**: Opciones de perfil y cerrar sesión

#### Menú Lateral (Sidebar)
Contiene todas las opciones disponibles según su rol:
- **Dashboard**: Pantalla principal con estadísticas
- **Usuarios**: Gestión de usuarios del sistema
- **Estudiantes**: Administración de estudiantes
- **Docentes**: Gestión de profesores
- **Cursos**: Administración de cursos y materias
- **Calificaciones**: Control de notas
- **Asistencia**: Registro de asistencia
- **Reportes**: Generación de informes

#### Área Principal
Muestra el contenido de la sección seleccionada.

### Navegación Básica
- **Hacer clic** en cualquier opción del menú lateral
- **Usar el botón "Atrás"** del navegador para regresar
- **Hacer clic en el logo** para volver al dashboard

## Roles y Permisos

### Administrador
**Acceso completo** a todas las funcionalidades:
- ✅ Gestión de usuarios
- ✅ Gestión de estudiantes y docentes
- ✅ Configuración de cursos y materias
- ✅ Control de calificaciones
- ✅ Control de asistencia
- ✅ Generación de reportes
- ✅ Configuración del sistema

### Docente
**Acceso limitado** a funcionalidades académicas:
- ❌ Gestión de usuarios
- ✅ Consulta de estudiantes de sus cursos
- ❌ Gestión de docentes
- ✅ Consulta de sus cursos y materias
- ✅ Control de calificaciones de sus materias
- ✅ Control de asistencia de sus cursos
- ✅ Reportes de sus cursos

### Estudiante
**Acceso de consulta** a su información:
- ❌ Gestión de usuarios
- ✅ Consulta de su información personal
- ❌ Gestión de docentes
- ✅ Consulta de sus cursos
- ✅ Consulta de sus calificaciones
- ✅ Consulta de su asistencia
- ✅ Reportes de su rendimiento

### Apoderado
**Acceso de consulta** a información del estudiante:
- ❌ Gestión de usuarios
- ✅ Consulta de información del estudiante
- ❌ Gestión de docentes
- ✅ Consulta de cursos del estudiante
- ✅ Consulta de calificaciones del estudiante
- ✅ Consulta de asistencia del estudiante
- ✅ Reportes del estudiante

## Funcionalidades por Rol

### Para Administradores

#### Dashboard
Al iniciar sesión verá:
- **Estadísticas generales**: Número total de estudiantes, docentes y cursos
- **Accesos rápidos**: Enlaces a las funciones más utilizadas
- **Actividad reciente**: Últimas acciones realizadas en el sistema

#### Gestión de Usuarios
**Crear nuevo usuario:**
1. Ir a "Usuarios" → "Nuevo Usuario"
2. Completar el formulario:
   - Nombre de usuario (único)
   - Email (único)
   - Contraseña temporal
   - Rol (Administrador, Docente, Estudiante, Apoderado)
3. Hacer clic en "Guardar"

**Editar usuario:**
1. Buscar el usuario en la lista
2. Hacer clic en el botón "Editar"
3. Modificar la información necesaria
4. Hacer clic en "Actualizar"

**Desactivar usuario:**
1. Seleccionar el usuario
2. Cambiar el estado a "Inactivo"
3. Confirmar la acción

#### Gestión de Estudiantes
**Registrar nuevo estudiante:**
1. Ir a "Estudiantes" → "Nuevo Estudiante"
2. Completar información personal:
   - Nombres y apellidos
   - Cédula de identidad
   - Fecha de nacimiento
   - Dirección y teléfono
3. Agregar información del apoderado:
   - Nombre del apoderado
   - Teléfono de contacto
4. Crear usuario del sistema (opcional)
5. Hacer clic en "Guardar"

**Matricular estudiante:**
1. Seleccionar el estudiante
2. Ir a la sección "Matrículas"
3. Seleccionar curso y año lectivo
4. Confirmar la matrícula

#### Gestión de Docentes
**Registrar nuevo docente:**
1. Ir a "Docentes" → "Nuevo Docente"
2. Completar información personal
3. Especificar especialidad académica
4. Crear usuario del sistema
5. Hacer clic en "Guardar"

**Asignar materias a docente:**
1. Seleccionar el docente
2. Ir a "Asignaciones"
3. Seleccionar curso y materia
4. Confirmar la asignación

#### Gestión de Cursos
**Crear nuevo curso:**
1. Ir a "Cursos" → "Nuevo Curso"
2. Especificar:
   - Nombre del curso
   - Nivel académico
   - Paralelo
   - Grado
   - Año lectivo
3. Hacer clic en "Guardar"

### Para Docentes

#### Dashboard del Docente
Muestra información específica de sus cursos:
- **Sus cursos asignados**
- **Número de estudiantes por curso**
- **Materias que imparte**
- **Accesos rápidos** a calificaciones y asistencia

#### Control de Calificaciones
**Registrar calificaciones:**
1. Ir a "Calificaciones"
2. Seleccionar su curso y materia
3. Seleccionar período académico (bimestre/trimestre)
4. Ingresar las notas para cada estudiante
5. Agregar observaciones si es necesario
6. Hacer clic en "Guardar Calificaciones"

**Modificar calificaciones:**
1. Buscar la calificación a modificar
2. Hacer clic en "Editar"
3. Cambiar la nota u observaciones
4. Guardar los cambios

#### Control de Asistencia
**Registrar asistencia diaria:**
1. Ir a "Asistencia"
2. Seleccionar su curso
3. Seleccionar la fecha (por defecto es hoy)
4. Marcar la asistencia de cada estudiante:
   - ✅ Presente
   - ❌ Ausente
   - ⏰ Tardanza
5. Agregar observaciones si es necesario
6. Hacer clic en "Guardar Asistencia"

#### Reportes para Docentes
**Generar reporte de calificaciones:**
1. Ir a "Reportes" → "Calificaciones"
2. Seleccionar curso y período
3. Hacer clic en "Generar Reporte"
4. Descargar el archivo PDF

**Generar reporte de asistencia:**
1. Ir a "Reportes" → "Asistencia"
2. Seleccionar curso y rango de fechas
3. Hacer clic en "Generar Reporte"
4. Descargar el archivo PDF

### Para Estudiantes

#### Dashboard del Estudiante
Información personalizada:
- **Sus calificaciones recientes**
- **Porcentaje de asistencia**
- **Próximas evaluaciones**
- **Horario de clases**

#### Consulta de Calificaciones
**Ver calificaciones:**
1. Ir a "Calificaciones"
2. Seleccionar el período académico
3. Ver las notas por materia
4. Leer observaciones de los docentes

**Descargar boleta:**
1. Ir a "Reportes" → "Mi Boleta"
2. Seleccionar el período
3. Hacer clic en "Generar Boleta"
4. Descargar el archivo PDF

#### Consulta de Asistencia
**Ver asistencia:**
1. Ir a "Asistencia"
2. Seleccionar rango de fechas
3. Ver el registro diario de asistencia
4. Consultar estadísticas de asistencia

### Para Apoderados

#### Dashboard del Apoderado
Información del estudiante a cargo:
- **Calificaciones del estudiante**
- **Asistencia del estudiante**
- **Información de contacto de docentes**
- **Próximas reuniones o eventos**

#### Seguimiento Académico
**Consultar calificaciones:**
1. Ir a "Calificaciones del Estudiante"
2. Ver notas por período y materia
3. Leer observaciones de docentes

**Consultar asistencia:**
1. Ir a "Asistencia del Estudiante"
2. Ver registro de asistencia
3. Consultar estadísticas mensuales

## Preguntas Frecuentes

### ¿Cómo cambio mi contraseña?
1. Hacer clic en su nombre en la barra superior
2. Seleccionar "Mi Perfil"
3. Hacer clic en "Cambiar Contraseña"
4. Ingresar contraseña actual y nueva contraseña
5. Confirmar los cambios

### ¿Por qué no veo todas las opciones del menú?
Las opciones del menú dependen de su rol en el sistema. Cada rol tiene acceso solo a las funcionalidades que necesita para su trabajo.

### ¿Cómo genero un reporte?
1. Ir a la sección "Reportes"
2. Seleccionar el tipo de reporte deseado
3. Configurar los filtros (fechas, cursos, etc.)
4. Hacer clic en "Generar Reporte"
5. Descargar el archivo PDF generado

### ¿Qué hago si encuentro un error?
1. Anotar el mensaje de error exacto
2. Anotar qué estaba haciendo cuando ocurrió
3. Contactar al soporte técnico con esta información

### ¿Puedo usar el sistema en mi teléfono móvil?
Sí, el sistema está diseñado para funcionar en dispositivos móviles. Simplemente abra el navegador de su teléfono e ingrese la dirección del sistema.

### ¿Cómo sé si mis datos se guardaron correctamente?
El sistema muestra mensajes de confirmación cuando los datos se guardan exitosamente. También puede verificar la información consultando los registros.

## Soporte Técnico

### Información de Contacto
- **Email**: soporte@colegio.edu
- **Teléfono**: +593 XX XXX XXXX
- **Horario de Atención**: Lunes a Viernes, 8:00 AM - 5:00 PM

### Antes de Contactar Soporte
Tenga lista la siguiente información:
- Su nombre de usuario
- Descripción detallada del problema
- Pasos que siguió antes del error
- Mensaje de error exacto (si aplica)
- Navegador web que está usando

### Recursos Adicionales
- **Videos tutoriales**: Disponibles en el portal del colegio
- **Manual completo**: Versión PDF descargable
- **Foro de usuarios**: Para consultas entre usuarios

### Consejos para un Mejor Rendimiento
1. **Use navegadores actualizados** (Chrome, Firefox, Safari, Edge)
2. **Mantenga una conexión estable** a Internet
3. **Cierre otras pestañas** que no esté usando
4. **Limpie la caché** del navegador periódicamente
5. **No comparta sus credenciales** con otras personas

---

## Conclusión

Este manual cubre las funcionalidades principales del Sistema de Gestión de Colegio. Para obtener ayuda adicional o reportar problemas, no dude en contactar al equipo de soporte técnico.

**¡Gracias por usar nuestro sistema!**

