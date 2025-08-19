# Rutas para gestión de calificaciones
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Grade, Student, Subject, Course, User
from database import db
from datetime import datetime

grades_bp = Blueprint('grades', __name__)

def check_admin_or_teacher_role():
    """Verificar si el usuario actual es administrador o docente"""
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return user and user.role.nombre_rol in ['Administrador', 'Docente']

@grades_bp.route('/', methods=['GET'])
@jwt_required()
def get_grades():
    """Obtener todas las calificaciones"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        student_id = request.args.get('student_id', type=int)
        course_id = request.args.get('course_id', type=int)
        
        query = Grade.query
        
        if student_id:
            query = query.filter_by(estudiante_id=student_id)
        if course_id:
            query = query.filter_by(curso_id=course_id)
        
        grades = query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'grades': [grade.to_dict() for grade in grades.items],
            'total': grades.total,
            'pages': grades.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@grades_bp.route('/<int:grade_id>', methods=['GET'])
@jwt_required()
def get_grade(grade_id):
    """Obtener una calificación por ID"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        grade = Grade.query.get(grade_id)
        if not grade:
            return jsonify({'error': 'Calificación no encontrada'}), 404
        
        # Verificar permisos: admin, docente, el propio estudiante o su apoderado
        if not (current_user.role.nombre_rol in ['Administrador', 'Docente'] or
                grade.estudiante.usuario_id == current_user_id or
                grade.estudiante.apoderado_id == current_user_id):
            return jsonify({'error': 'Acceso denegado'}), 403
        
        return jsonify({'grade': grade.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@grades_bp.route('/', methods=['POST'])
@jwt_required()
def create_grade():
    """Registrar una nueva calificación"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        data = request.get_json()
        
        # Validar datos requeridos
        required_fields = ['estudiante_id', 'materia_id', 'curso_id', 'bimestre_trimestre', 'nota']
        for field in required_fields:
            if data.get(field) is None:
                return jsonify({'error': f'El campo {field} es requerido'}), 400
        
        # Verificar que las entidades relacionadas existan
        student = Student.query.get(data['estudiante_id'])
        if not student:
            return jsonify({'error': 'Estudiante no encontrado'}), 400
        
        subject = Subject.query.get(data['materia_id'])
        if not subject:
            return jsonify({'error': 'Materia no encontrada'}), 400
        
        course = Course.query.get(data['curso_id'])
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 400
        
        # Validar nota
        nota = float(data['nota'])
        if nota < 0 or nota > 20:
            return jsonify({'error': 'La nota debe estar entre 0 y 20'}), 400
        
        # Verificar si ya existe una calificación para este estudiante, materia, curso y bimestre
        existing_grade = Grade.query.filter_by(
            estudiante_id=data['estudiante_id'],
            materia_id=data['materia_id'],
            curso_id=data['curso_id'],
            bimestre_trimestre=data['bimestre_trimestre']
        ).first()
        
        if existing_grade:
            return jsonify({'error': 'Ya existe una calificación para este estudiante en esta materia y bimestre'}), 400
        
        # Crear calificación
        grade = Grade(
            estudiante_id=data['estudiante_id'],
            materia_id=data['materia_id'],
            curso_id=data['curso_id'],
            bimestre_trimestre=data['bimestre_trimestre'],
            nota=nota
        )
        
        db.session.add(grade)
        db.session.commit()
        
        return jsonify({
            'message': 'Calificación registrada exitosamente',
            'grade': grade.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@grades_bp.route('/<int:grade_id>', methods=['PUT'])
@jwt_required()
def update_grade(grade_id):
    """Actualizar una calificación"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        grade = Grade.query.get(grade_id)
        if not grade:
            return jsonify({'error': 'Calificación no encontrada'}), 404
        
        data = request.get_json()
        
        # Actualizar nota
        if 'nota' in data:
            nota = float(data['nota'])
            if nota < 0 or nota > 20:
                return jsonify({'error': 'La nota debe estar entre 0 y 20'}), 400
            grade.nota = nota
        
        # Actualizar bimestre/trimestre
        if 'bimestre_trimestre' in data:
            # Verificar que no exista otra calificación para el nuevo bimestre
            existing_grade = Grade.query.filter_by(
                estudiante_id=grade.estudiante_id,
                materia_id=grade.materia_id,
                curso_id=grade.curso_id,
                bimestre_trimestre=data['bimestre_trimestre']
            ).filter(Grade.calificacion_id != grade_id).first()
            
            if existing_grade:
                return jsonify({'error': 'Ya existe una calificación para este bimestre'}), 400
            
            grade.bimestre_trimestre = data['bimestre_trimestre']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Calificación actualizada exitosamente',
            'grade': grade.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@grades_bp.route('/<int:grade_id>', methods=['DELETE'])
@jwt_required()
def delete_grade(grade_id):
    """Eliminar una calificación"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        grade = Grade.query.get(grade_id)
        if not grade:
            return jsonify({'error': 'Calificación no encontrada'}), 404
        
        db.session.delete(grade)
        db.session.commit()
        
        return jsonify({'message': 'Calificación eliminada exitosamente'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@grades_bp.route('/student/<int:student_id>', methods=['GET'])
@jwt_required()
def get_student_grades(student_id):
    """Obtener todas las calificaciones de un estudiante"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        student = Student.query.get(student_id)
        if not student:
            return jsonify({'error': 'Estudiante no encontrado'}), 404
        
        # Verificar permisos: admin, docente, el propio estudiante o su apoderado
        if not (current_user.role.nombre_rol in ['Administrador', 'Docente'] or
                student.usuario_id == current_user_id or
                student.apoderado_id == current_user_id):
            return jsonify({'error': 'Acceso denegado'}), 403
        
        grades = Grade.query.filter_by(estudiante_id=student_id).all()
        
        return jsonify({
            'student': student.to_dict(),
            'grades': [grade.to_dict() for grade in grades]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

