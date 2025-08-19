# Rutas para gestión de usuarios
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, Role, Teacher, Student
from database import db
from werkzeug.security import generate_password_hash

users_bp = Blueprint('users', __name__)

def check_admin_role():
    """Verificar si el usuario actual es administrador"""
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return user and user.role.nombre_rol == 'Administrador'

@users_bp.route('/', methods=['GET'])
@jwt_required()
def get_users():
    """Obtener todos los usuarios"""
    try:
        if not check_admin_role():
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        users = User.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'users': [user.to_dict() for user in users.items],
            'total': users.total,
            'pages': users.pages,
            'current_page': page
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@users_bp.route('/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    """Obtener un usuario por ID"""
    try:
        current_user_id = get_jwt_identity()
        
        # Los usuarios pueden ver su propio perfil, los admins pueden ver cualquiera
        if current_user_id != user_id and not check_admin_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        
        return jsonify({'user': user.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@users_bp.route('/', methods=['POST'])
@jwt_required()
def create_user():
    """Crear un nuevo usuario"""
    try:
        if not check_admin_role():
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        data = request.get_json()
        
        # Validar datos requeridos
        required_fields = ['nombre_usuario', 'email', 'password', 'rol_id']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'El campo {field} es requerido'}), 400
        
        # Verificar que el usuario no exista
        existing_user = User.query.filter(
            (User.nombre_usuario == data['nombre_usuario']) | 
            (User.email == data['email'])
        ).first()
        
        if existing_user:
            return jsonify({'error': 'El usuario o email ya existe'}), 400
        
        # Verificar que el rol exista
        role = Role.query.get(data['rol_id'])
        if not role:
            return jsonify({'error': 'Rol no válido'}), 400
        
        # Crear nuevo usuario
        user = User(
            nombre_usuario=data['nombre_usuario'],
            email=data['email'],
            rol_id=data['rol_id'],
            activo=data.get('activo', True)
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({
            'message': 'Usuario creado exitosamente',
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@users_bp.route('/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    """Actualizar un usuario"""
    try:
        current_user_id = get_jwt_identity()
        
        # Los usuarios pueden actualizar su propio perfil, los admins pueden actualizar cualquiera
        if current_user_id != user_id and not check_admin_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        
        data = request.get_json()
        
        # Actualizar campos permitidos
        if 'email' in data:
            # Verificar que el email no esté en uso por otro usuario
            existing_user = User.query.filter(
                User.email == data['email'],
                User.usuario_id != user_id
            ).first()
            if existing_user:
                return jsonify({'error': 'El email ya está en uso'}), 400
            user.email = data['email']
        
        if 'nombre_usuario' in data:
            # Verificar que el nombre de usuario no esté en uso por otro usuario
            existing_user = User.query.filter(
                User.nombre_usuario == data['nombre_usuario'],
                User.usuario_id != user_id
            ).first()
            if existing_user:
                return jsonify({'error': 'El nombre de usuario ya está en uso'}), 400
            user.nombre_usuario = data['nombre_usuario']
        
        # Solo los administradores pueden cambiar el rol y estado
        if check_admin_role():
            if 'rol_id' in data:
                role = Role.query.get(data['rol_id'])
                if not role:
                    return jsonify({'error': 'Rol no válido'}), 400
                user.rol_id = data['rol_id']
            
            if 'activo' in data:
                user.activo = data['activo']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Usuario actualizado exitosamente',
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@users_bp.route('/<int:user_id>', methods=['DELETE'])
@jwt_required()
def delete_user(user_id):
    """Eliminar un usuario"""
    try:
        if not check_admin_role():
            return jsonify({'error': 'Acceso denegado. Se requieren permisos de administrador'}), 403
        
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        
        # No permitir eliminar el propio usuario
        current_user_id = get_jwt_identity()
        if current_user_id == user_id:
            return jsonify({'error': 'No puedes eliminar tu propio usuario'}), 400
        
        # Verificar si el usuario tiene datos relacionados
        if user.docente or user.estudiante:
            return jsonify({'error': 'No se puede eliminar el usuario porque tiene datos relacionados'}), 400
        
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'message': 'Usuario eliminado exitosamente'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@users_bp.route('/roles', methods=['GET'])
@jwt_required()
def get_roles():
    """Obtener todos los roles"""
    try:
        roles = Role.query.all()
        return jsonify({
            'roles': [role.to_dict() for role in roles]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

