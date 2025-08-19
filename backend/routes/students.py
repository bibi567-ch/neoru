# Rutas para gestión de estudiantes
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Student, User, Role
from database import db
from datetime import datetime

students_bp = Blueprint('students', __name__)

def check_admin_or_teacher_role():
    """Verificar si el usuario actual es administrador o docente"""
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return user and user.role.nombre_rol in ['Administrador', 'Docente']

@students_bp.route('/', methods=['GET'])
@jwt_required()
def get_students():
    """Obtener todos los estudiantes"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        students = Student.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'students': [student.to_dict() for student in students.items],
            'total': students.total,
            'pages': students.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@students_bp.route('/<int:student_id>', methods=['GET'])
@jwt_required()
def get_student(student_id):
    """Obtener un estudiante por ID"""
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
        
        return jsonify({'student': student.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@students_bp.route('/', methods=['POST'])
@jwt_required()
def create_student():
    """Crear un nuevo estudiante"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        data = request.get_json()
        
        # Validar datos requeridos
        required_fields = ['nombres', 'apellidos', 'email', 'password']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'El campo {field} es requerido'}), 400
        
        # Crear usuario para el estudiante
        student_role = Role.query.filter_by(nombre_rol='Estudiante').first()
        if not student_role:
            return jsonify({'error': 'Rol de estudiante no encontrado'}), 500
        
        # Generar nombre de usuario único
        base_username = f"{data['nombres'].lower().replace(' ', '')}.{data['apellidos'].lower().replace(' ', '')}"
        username = base_username
        counter = 1
        while User.query.filter_by(nombre_usuario=username).first():
            username = f"{base_username}{counter}"
            counter += 1
        
        # Verificar que el email no exista
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'El email ya está en uso'}), 400
        
        # Crear usuario
        user = User(
            nombre_usuario=username,
            email=data['email'],
            rol_id=student_role.rol_id,
            activo=True
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.flush()  # Para obtener el ID del usuario
        
        # Crear estudiante
        student = Student(
            usuario_id=user.usuario_id,
            nombres=data['nombres'],
            apellidos=data['apellidos'],
            dni=data.get('dni'),
            telefono=data.get('telefono'),
            email=data['email'],
            apoderado_id=data.get('apoderado_id')
        )
        
        if data.get('fecha_nacimiento'):
            try:
                student.fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        
        db.session.add(student)
        db.session.commit()
        
        return jsonify({
            'message': 'Estudiante creado exitosamente',
            'student': student.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@students_bp.route('/<int:student_id>', methods=['PUT'])
@jwt_required()
def update_student(student_id):
    """Actualizar un estudiante"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        student = Student.query.get(student_id)
        if not student:
            return jsonify({'error': 'Estudiante no encontrado'}), 404
        
        # Solo administradores pueden actualizar estudiantes
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        data = request.get_json()
        
        # Actualizar campos del estudiante
        if 'nombres' in data:
            student.nombres = data['nombres']
        if 'apellidos' in data:
            student.apellidos = data['apellidos']
        if 'dni' in data:
            # Verificar que el DNI no esté en uso por otro estudiante
            existing_student = Student.query.filter(
                Student.dni == data['dni'],
                Student.estudiante_id != student_id
            ).first()
            if existing_student:
                return jsonify({'error': 'El DNI ya está en uso'}), 400
            student.dni = data['dni']
        if 'telefono' in data:
            student.telefono = data['telefono']
        if 'email' in data:
            # Actualizar también el email del usuario
            if User.query.filter(
                User.email == data['email'],
                User.usuario_id != student.usuario_id
            ).first():
                return jsonify({'error': 'El email ya está en uso'}), 400
            student.email = data['email']
            student.usuario.email = data['email']
        if 'apoderado_id' in data:
            student.apoderado_id = data['apoderado_id']
        if 'fecha_nacimiento' in data:
            try:
                student.fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        
        db.session.commit()
        
        return jsonify({
            'message': 'Estudiante actualizado exitosamente',
            'student': student.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@students_bp.route('/<int:student_id>', methods=['DELETE'])
@jwt_required()
def delete_student(student_id):
    """Eliminar un estudiante"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        student = Student.query.get(student_id)
        if not student:
            return jsonify({'error': 'Estudiante no encontrado'}), 404
        
        # Verificar si el estudiante tiene datos relacionados
        if student.matriculas or student.calificaciones or student.asistencias:
            return jsonify({'error': 'No se puede eliminar el estudiante porque tiene datos académicos relacionados'}), 400
        
        # Eliminar usuario asociado
        user = student.usuario
        db.session.delete(student)
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'message': 'Estudiante eliminado exitosamente'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

