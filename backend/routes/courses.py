# Rutas para gestión de cursos
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Course, Subject, Level, Parallel, Teacher, AcademicPeriod, User
from database import db

courses_bp = Blueprint('courses', __name__)

def check_admin_or_teacher_role():
    """Verificar si el usuario actual es administrador o docente"""
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return user and user.role.nombre_rol in ['Administrador', 'Docente']

@courses_bp.route('/', methods=['GET'])
@jwt_required()
def get_courses():
    """Obtener todos los cursos"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        courses = Course.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'courses': [course.to_dict() for course in courses.items],
            'total': courses.total,
            'pages': courses.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/<int:course_id>', methods=['GET'])
@jwt_required()
def get_course(course_id):
    """Obtener un curso por ID"""
    try:
        course = Course.query.get(course_id)
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 404
        
        return jsonify({'course': course.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/', methods=['POST'])
@jwt_required()
def create_course():
    """Crear un nuevo curso"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        data = request.get_json()
        
        # Validar datos requeridos
        required_fields = ['nombre_curso', 'nivel_id', 'materia_id', 'docente_id', 'periodo_academico_id']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'El campo {field} es requerido'}), 400
        
        # Verificar que las entidades relacionadas existan
        level = Level.query.get(data['nivel_id'])
        if not level:
            return jsonify({'error': 'Nivel no encontrado'}), 400
        
        subject = Subject.query.get(data['materia_id'])
        if not subject:
            return jsonify({'error': 'Materia no encontrada'}), 400
        
        teacher = Teacher.query.get(data['docente_id'])
        if not teacher:
            return jsonify({'error': 'Docente no encontrado'}), 400
        
        period = AcademicPeriod.query.get(data['periodo_academico_id'])
        if not period:
            return jsonify({'error': 'Período académico no encontrado'}), 400
        
        # Verificar paralelo si se proporciona
        parallel = None
        if data.get('paralelo_id'):
            parallel = Parallel.query.get(data['paralelo_id'])
            if not parallel:
                return jsonify({'error': 'Paralelo no encontrado'}), 400
        
        # Crear curso
        course = Course(
            nombre_curso=data['nombre_curso'],
            nivel_id=data['nivel_id'],
            paralelo_id=data.get('paralelo_id'),
            materia_id=data['materia_id'],
            docente_id=data['docente_id'],
            periodo_academico_id=data['periodo_academico_id']
        )
        
        db.session.add(course)
        db.session.commit()
        
        return jsonify({
            'message': 'Curso creado exitosamente',
            'course': course.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/<int:course_id>', methods=['PUT'])
@jwt_required()
def update_course(course_id):
    """Actualizar un curso"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        course = Course.query.get(course_id)
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 404
        
        data = request.get_json()
        
        # Actualizar campos del curso
        if 'nombre_curso' in data:
            course.nombre_curso = data['nombre_curso']
        
        if 'nivel_id' in data:
            level = Level.query.get(data['nivel_id'])
            if not level:
                return jsonify({'error': 'Nivel no encontrado'}), 400
            course.nivel_id = data['nivel_id']
        
        if 'paralelo_id' in data:
            if data['paralelo_id']:
                parallel = Parallel.query.get(data['paralelo_id'])
                if not parallel:
                    return jsonify({'error': 'Paralelo no encontrado'}), 400
            course.paralelo_id = data['paralelo_id']
        
        if 'materia_id' in data:
            subject = Subject.query.get(data['materia_id'])
            if not subject:
                return jsonify({'error': 'Materia no encontrada'}), 400
            course.materia_id = data['materia_id']
        
        if 'docente_id' in data:
            teacher = Teacher.query.get(data['docente_id'])
            if not teacher:
                return jsonify({'error': 'Docente no encontrado'}), 400
            course.docente_id = data['docente_id']
        
        if 'periodo_academico_id' in data:
            period = AcademicPeriod.query.get(data['periodo_academico_id'])
            if not period:
                return jsonify({'error': 'Período académico no encontrado'}), 400
            course.periodo_academico_id = data['periodo_academico_id']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Curso actualizado exitosamente',
            'course': course.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/<int:course_id>', methods=['DELETE'])
@jwt_required()
def delete_course(course_id):
    """Eliminar un curso"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        course = Course.query.get(course_id)
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 404
        
        # Verificar si el curso tiene datos relacionados
        if course.matriculas or course.calificaciones or course.asistencias:
            return jsonify({'error': 'No se puede eliminar el curso porque tiene datos académicos relacionados'}), 400
        
        db.session.delete(course)
        db.session.commit()
        
        return jsonify({'message': 'Curso eliminado exitosamente'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Rutas para entidades relacionadas

@courses_bp.route('/subjects', methods=['GET'])
@jwt_required()
def get_subjects():
    """Obtener todas las materias"""
    try:
        subjects = Subject.query.all()
        return jsonify({
            'subjects': [subject.to_dict() for subject in subjects]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/subjects', methods=['POST'])
@jwt_required()
def create_subject():
    """Crear una nueva materia"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        data = request.get_json()
        
        if not data.get('nombre_materia'):
            return jsonify({'error': 'El nombre de la materia es requerido'}), 400
        
        # Verificar que la materia no exista
        existing_subject = Subject.query.filter_by(nombre_materia=data['nombre_materia']).first()
        if existing_subject:
            return jsonify({'error': 'La materia ya existe'}), 400
        
        subject = Subject(nombre_materia=data['nombre_materia'])
        db.session.add(subject)
        db.session.commit()
        
        return jsonify({
            'message': 'Materia creada exitosamente',
            'subject': subject.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/levels', methods=['GET'])
@jwt_required()
def get_levels():
    """Obtener todos los niveles"""
    try:
        levels = Level.query.all()
        return jsonify({
            'levels': [level.to_dict() for level in levels]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/parallels', methods=['GET'])
@jwt_required()
def get_parallels():
    """Obtener todos los paralelos"""
    try:
        parallels = Parallel.query.all()
        return jsonify({
            'parallels': [parallel.to_dict() for parallel in parallels]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@courses_bp.route('/periods', methods=['GET'])
@jwt_required()
def get_academic_periods():
    """Obtener todos los períodos académicos"""
    try:
        periods = AcademicPeriod.query.all()
        return jsonify({
            'periods': [period.to_dict() for period in periods]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

