# Rutas para gestión de asistencias
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Attendance, Student, Course, User
from database import db
from datetime import datetime

attendance_bp = Blueprint('attendance', __name__)

def check_admin_or_teacher_role():
    """Verificar si el usuario actual es administrador o docente"""
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return user and user.role.nombre_rol in ['Administrador', 'Docente']

@attendance_bp.route('/', methods=['GET'])
@jwt_required()
def get_attendances():
    """Obtener todas las asistencias"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        student_id = request.args.get('student_id', type=int)
        course_id = request.args.get('course_id', type=int)
        fecha = request.args.get('fecha')
        
        query = Attendance.query
        
        if student_id:
            query = query.filter_by(estudiante_id=student_id)
        if course_id:
            query = query.filter_by(curso_id=course_id)
        if fecha:
            try:
                fecha_obj = datetime.strptime(fecha, '%Y-%m-%d').date()
                query = query.filter_by(fecha=fecha_obj)
            except ValueError:
                return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        
        attendances = query.order_by(Attendance.fecha.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'attendances': [attendance.to_dict() for attendance in attendances.items],
            'total': attendances.total,
            'pages': attendances.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/<int:attendance_id>', methods=['GET'])
@jwt_required()
def get_attendance(attendance_id):
    """Obtener una asistencia por ID"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        attendance = Attendance.query.get(attendance_id)
        if not attendance:
            return jsonify({'error': 'Asistencia no encontrada'}), 404
        
        # Verificar permisos: admin, docente, el propio estudiante o su apoderado
        if not (current_user.role.nombre_rol in ['Administrador', 'Docente'] or
                attendance.estudiante.usuario_id == current_user_id or
                attendance.estudiante.apoderado_id == current_user_id):
            return jsonify({'error': 'Acceso denegado'}), 403
        
        return jsonify({'attendance': attendance.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/', methods=['POST'])
@jwt_required()
def create_attendance():
    """Registrar una nueva asistencia"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        data = request.get_json()
        
        # Validar datos requeridos
        required_fields = ['estudiante_id', 'curso_id', 'fecha', 'estado']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'El campo {field} es requerido'}), 400
        
        # Verificar que las entidades relacionadas existan
        student = Student.query.get(data['estudiante_id'])
        if not student:
            return jsonify({'error': 'Estudiante no encontrado'}), 400
        
        course = Course.query.get(data['curso_id'])
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 400
        
        # Validar fecha
        try:
            fecha_obj = datetime.strptime(data['fecha'], '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        
        # Validar estado
        estados_validos = ['Presente', 'Ausente', 'Tardanza']
        if data['estado'] not in estados_validos:
            return jsonify({'error': f'Estado inválido. Debe ser uno de: {", ".join(estados_validos)}'}), 400
        
        # Verificar si ya existe una asistencia para este estudiante, curso y fecha
        existing_attendance = Attendance.query.filter_by(
            estudiante_id=data['estudiante_id'],
            curso_id=data['curso_id'],
            fecha=fecha_obj
        ).first()
        
        if existing_attendance:
            return jsonify({'error': 'Ya existe un registro de asistencia para este estudiante en esta fecha y curso'}), 400
        
        # Crear asistencia
        attendance = Attendance(
            estudiante_id=data['estudiante_id'],
            curso_id=data['curso_id'],
            fecha=fecha_obj,
            estado=data['estado'],
            observaciones=data.get('observaciones')
        )
        
        db.session.add(attendance)
        db.session.commit()
        
        return jsonify({
            'message': 'Asistencia registrada exitosamente',
            'attendance': attendance.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/<int:attendance_id>', methods=['PUT'])
@jwt_required()
def update_attendance(attendance_id):
    """Actualizar una asistencia"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        attendance = Attendance.query.get(attendance_id)
        if not attendance:
            return jsonify({'error': 'Asistencia no encontrada'}), 404
        
        data = request.get_json()
        
        # Actualizar estado
        if 'estado' in data:
            estados_validos = ['Presente', 'Ausente', 'Tardanza']
            if data['estado'] not in estados_validos:
                return jsonify({'error': f'Estado inválido. Debe ser uno de: {", ".join(estados_validos)}'}), 400
            attendance.estado = data['estado']
        
        # Actualizar observaciones
        if 'observaciones' in data:
            attendance.observaciones = data['observaciones']
        
        # Actualizar fecha
        if 'fecha' in data:
            try:
                fecha_obj = datetime.strptime(data['fecha'], '%Y-%m-%d').date()
                
                # Verificar que no exista otra asistencia para la nueva fecha
                existing_attendance = Attendance.query.filter_by(
                    estudiante_id=attendance.estudiante_id,
                    curso_id=attendance.curso_id,
                    fecha=fecha_obj
                ).filter(Attendance.asistencia_id != attendance_id).first()
                
                if existing_attendance:
                    return jsonify({'error': 'Ya existe un registro de asistencia para esta fecha'}), 400
                
                attendance.fecha = fecha_obj
            except ValueError:
                return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        
        db.session.commit()
        
        return jsonify({
            'message': 'Asistencia actualizada exitosamente',
            'attendance': attendance.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/<int:attendance_id>', methods=['DELETE'])
@jwt_required()
def delete_attendance(attendance_id):
    """Eliminar una asistencia"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        attendance = Attendance.query.get(attendance_id)
        if not attendance:
            return jsonify({'error': 'Asistencia no encontrada'}), 404
        
        db.session.delete(attendance)
        db.session.commit()
        
        return jsonify({'message': 'Asistencia eliminada exitosamente'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/student/<int:student_id>', methods=['GET'])
@jwt_required()
def get_student_attendances(student_id):
    """Obtener todas las asistencias de un estudiante"""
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
        
        attendances = Attendance.query.filter_by(estudiante_id=student_id).order_by(Attendance.fecha.desc()).all()
        
        return jsonify({
            'student': student.to_dict(),
            'attendances': [attendance.to_dict() for attendance in attendances]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@attendance_bp.route('/course/<int:course_id>/date/<string:fecha>', methods=['GET'])
@jwt_required()
def get_course_attendance_by_date(course_id, fecha):
    """Obtener asistencias de un curso en una fecha específica"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        course = Course.query.get(course_id)
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 404
        
        try:
            fecha_obj = datetime.strptime(fecha, '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        
        attendances = Attendance.query.filter_by(curso_id=course_id, fecha=fecha_obj).all()
        
        return jsonify({
            'course': course.to_dict(),
            'fecha': fecha,
            'attendances': [attendance.to_dict() for attendance in attendances]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

