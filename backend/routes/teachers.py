# Rutas para gestión de docentes
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Teacher, User, Role
from database import db
from datetime import datetime

teachers_bp = Blueprint('teachers', __name__)

def check_admin_role():
    """Verificar si el usuario actual es administrador"""
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return user and user.role.nombre_rol == 'Administrador'

@teachers_bp.route('/', methods=['GET'])
@jwt_required()
def get_teachers():
    """Obtener todos los docentes"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        teachers = Teacher.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'teachers': [teacher.to_dict() for teacher in teachers.items],
            'total': teachers.total,
            'pages': teachers.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@teachers_bp.route('/<int:teacher_id>', methods=['GET'])
@jwt_required()
def get_teacher(teacher_id):
    """Obtener un docente por ID"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        teacher = Teacher.query.get(teacher_id)
        if not teacher:
            return jsonify({'error': 'Docente no encontrado'}), 404
        
        # Verificar permisos: admin o el propio docente
        if not (current_user.role.nombre_rol == 'Administrador' or
                teacher.usuario_id == current_user_id):
            return jsonify({'error': 'Acceso denegado'}), 403
        
        return jsonify({'teacher': teacher.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@teachers_bp.route('/', methods=['POST'])
@jwt_required()
def create_teacher():
    """Crear un nuevo docente"""
    try:
        if not check_admin_role():
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        data = request.get_json()
        
        # Validar datos requeridos
        required_fields = ['nombres', 'apellidos', 'email', 'password']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'El campo {field} es requerido'}), 400
        
        # Crear usuario para el docente
        teacher_role = Role.query.filter_by(nombre_rol='Docente').first()
        if not teacher_role:
            return jsonify({'error': 'Rol de docente no encontrado'}), 500
        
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
            rol_id=teacher_role.rol_id,
            activo=True
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.flush()  # Para obtener el ID del usuario
        
        # Crear docente
        teacher = Teacher(
            usuario_id=user.usuario_id,
            nombres=data['nombres'],
            apellidos=data['apellidos'],
            dni=data.get('dni'),
            telefono=data.get('telefono'),
            email=data['email']
        )
        
        if data.get('fecha_nacimiento'):
            try:
                teacher.fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        
        if data.get('fecha_contratacion'):
            try:
                teacher.fecha_contratacion = datetime.strptime(data['fecha_contratacion'], '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'error': 'Formato de fecha de contratación inválido. Use YYYY-MM-DD'}), 400
        
        db.session.add(teacher)
        db.session.commit()
        
        return jsonify({
            'message': 'Docente creado exitosamente',
            'teacher': teacher.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@teachers_bp.route('/<int:teacher_id>', methods=['PUT'])
@jwt_required()
def update_teacher(teacher_id):
    """Actualizar un docente"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        teacher = Teacher.query.get(teacher_id)
        if not teacher:
            return jsonify({'error': 'Docente no encontrado'}), 404
        
        # Solo administradores pueden actualizar docentes
        if current_user.role.nombre_rol != 'Administrador':
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        data = request.get_json()
        
        # Actualizar campos del docente
        if 'nombres' in data:
            teacher.nombres = data['nombres']
        if 'apellidos' in data:
            teacher.apellidos = data['apellidos']
        if 'dni' in data:
            # Verificar que el DNI no esté en uso por otro docente
            existing_teacher = Teacher.query.filter(
                Teacher.dni == data['dni'],
                Teacher.docente_id != teacher_id
            ).first()
            if existing_teacher:
                return jsonify({'error': 'El DNI ya está en uso'}), 400
            teacher.dni = data['dni']
        if 'telefono' in data:
            teacher.telefono = data['telefono']
        if 'email' in data:
            # Actualizar también el email del usuario
            if User.query.filter(
                User.email == data['email'],
                User.usuario_id != teacher.usuario_id
            ).first():
                return jsonify({'error': 'El email ya está en uso'}), 400
            teacher.email = data['email']
            teacher.usuario.email = data['email']
        if 'fecha_nacimiento' in data:
            try:
                teacher.fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'error': 'Formato de fecha inválido. Use YYYY-MM-DD'}), 400
        if 'fecha_contratacion' in data:
            try:
                teacher.fecha_contratacion = datetime.strptime(data['fecha_contratacion'], '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'error': 'Formato de fecha de contratación inválido. Use YYYY-MM-DD'}), 400
        
        db.session.commit()
        
        return jsonify({
            'message': 'Docente actualizado exitosamente',
            'teacher': teacher.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@teachers_bp.route('/<int:teacher_id>', methods=['DELETE'])
@jwt_required()
def delete_teacher(teacher_id):
    """Eliminar un docente"""
    try:
        if not check_admin_role():
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        teacher = Teacher.query.get(teacher_id)
        if not teacher:
            return jsonify({'error': 'Docente no encontrado'}), 404
        
        # Verificar si el docente tiene cursos asignados
        if teacher.cursos:
            return jsonify({'error': 'No se puede eliminar el docente porque tiene cursos asignados'}), 400
        
        # Eliminar usuario asociado
        user = teacher.usuario
        db.session.delete(teacher)
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'message': 'Docente eliminado exitosamente'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

