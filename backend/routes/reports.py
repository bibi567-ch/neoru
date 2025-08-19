# Rutas para reportes y estadísticas
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Grade, Attendance, Student, Course, Subject, User
from database import db
from sqlalchemy import func, and_
from datetime import datetime, timedelta

reports_bp = Blueprint('reports', __name__)

def check_admin_or_teacher_role():
    """Verificar si el usuario actual es administrador o docente"""
    current_user_id = get_jwt_identity()
    user = User.query.get(current_user_id)
    return user and user.role.nombre_rol in ['Administrador', 'Docente']

@reports_bp.route('/student/<int:student_id>/grades', methods=['GET'])
@jwt_required()
def get_student_grade_report(student_id):
    """Generar boleta de calificaciones de un estudiante"""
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
        
        # Obtener calificaciones agrupadas por materia y bimestre
        grades_query = db.session.query(
            Grade.materia_id,
            Subject.nombre_materia,
            Grade.bimestre_trimestre,
            Grade.nota
        ).join(Subject).filter(Grade.estudiante_id == student_id).order_by(
            Subject.nombre_materia, Grade.bimestre_trimestre
        )
        
        grades_data = {}
        for grade in grades_query:
            materia = grade.nombre_materia
            if materia not in grades_data:
                grades_data[materia] = {}
            grades_data[materia][grade.bimestre_trimestre] = float(grade.nota)
        
        # Calcular promedios por materia
        subject_averages = {}
        for materia, bimestres in grades_data.items():
            if bimestres:
                subject_averages[materia] = sum(bimestres.values()) / len(bimestres)
        
        # Calcular promedio general
        general_average = sum(subject_averages.values()) / len(subject_averages) if subject_averages else 0
        
        return jsonify({
            'student': student.to_dict(),
            'grades_by_subject': grades_data,
            'subject_averages': subject_averages,
            'general_average': round(general_average, 2)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/student/<int:student_id>/attendance', methods=['GET'])
@jwt_required()
def get_student_attendance_report(student_id):
    """Generar reporte de asistencia de un estudiante"""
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
        
        # Obtener parámetros de fecha
        fecha_inicio = request.args.get('fecha_inicio')
        fecha_fin = request.args.get('fecha_fin')
        
        query = Attendance.query.filter_by(estudiante_id=student_id)
        
        if fecha_inicio:
            try:
                fecha_inicio_obj = datetime.strptime(fecha_inicio, '%Y-%m-%d').date()
                query = query.filter(Attendance.fecha >= fecha_inicio_obj)
            except ValueError:
                return jsonify({'error': 'Formato de fecha de inicio inválido. Use YYYY-MM-DD'}), 400
        
        if fecha_fin:
            try:
                fecha_fin_obj = datetime.strptime(fecha_fin, '%Y-%m-%d').date()
                query = query.filter(Attendance.fecha <= fecha_fin_obj)
            except ValueError:
                return jsonify({'error': 'Formato de fecha de fin inválido. Use YYYY-MM-DD'}), 400
        
        attendances = query.order_by(Attendance.fecha.desc()).all()
        
        # Calcular estadísticas
        total_days = len(attendances)
        present_days = len([a for a in attendances if a.estado == 'Presente'])
        absent_days = len([a for a in attendances if a.estado == 'Ausente'])
        late_days = len([a for a in attendances if a.estado == 'Tardanza'])
        
        attendance_percentage = (present_days / total_days * 100) if total_days > 0 else 0
        
        return jsonify({
            'student': student.to_dict(),
            'period': {
                'fecha_inicio': fecha_inicio,
                'fecha_fin': fecha_fin
            },
            'statistics': {
                'total_days': total_days,
                'present_days': present_days,
                'absent_days': absent_days,
                'late_days': late_days,
                'attendance_percentage': round(attendance_percentage, 2)
            },
            'attendances': [attendance.to_dict() for attendance in attendances]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/course/<int:course_id>/performance', methods=['GET'])
@jwt_required()
def get_course_performance_report(course_id):
    """Generar reporte de rendimiento académico por curso"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        course = Course.query.get(course_id)
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 404
        
        # Obtener calificaciones del curso
        grades_query = db.session.query(
            Grade.estudiante_id,
            Student.nombres,
            Student.apellidos,
            Grade.bimestre_trimestre,
            Grade.nota
        ).join(Student).filter(Grade.curso_id == course_id).order_by(
            Student.apellidos, Student.nombres, Grade.bimestre_trimestre
        )
        
        # Organizar datos por estudiante
        students_data = {}
        for grade in grades_query:
            student_key = f"{grade.nombres} {grade.apellidos}"
            if student_key not in students_data:
                students_data[student_key] = {
                    'estudiante_id': grade.estudiante_id,
                    'nombre': student_key,
                    'grades': {},
                    'average': 0
                }
            students_data[student_key]['grades'][grade.bimestre_trimestre] = float(grade.nota)
        
        # Calcular promedios por estudiante
        for student_data in students_data.values():
            grades = student_data['grades']
            if grades:
                student_data['average'] = round(sum(grades.values()) / len(grades), 2)
        
        # Calcular estadísticas del curso
        all_averages = [data['average'] for data in students_data.values() if data['average'] > 0]
        course_average = sum(all_averages) / len(all_averages) if all_averages else 0
        
        # Contar estudiantes por rango de notas
        excellent = len([avg for avg in all_averages if avg >= 18])
        good = len([avg for avg in all_averages if 15 <= avg < 18])
        regular = len([avg for avg in all_averages if 11 <= avg < 15])
        poor = len([avg for avg in all_averages if avg < 11])
        
        return jsonify({
            'course': course.to_dict(),
            'students_performance': list(students_data.values()),
            'course_statistics': {
                'course_average': round(course_average, 2),
                'total_students': len(students_data),
                'performance_distribution': {
                    'excellent': excellent,  # 18-20
                    'good': good,           # 15-17
                    'regular': regular,     # 11-14
                    'poor': poor           # 0-10
                }
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/course/<int:course_id>/attendance', methods=['GET'])
@jwt_required()
def get_course_attendance_report(course_id):
    """Generar reporte de asistencia por curso"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        course = Course.query.get(course_id)
        if not course:
            return jsonify({'error': 'Curso no encontrado'}), 404
        
        # Obtener parámetros de fecha
        fecha_inicio = request.args.get('fecha_inicio')
        fecha_fin = request.args.get('fecha_fin')
        
        query = db.session.query(
            Attendance.estudiante_id,
            Student.nombres,
            Student.apellidos,
            Attendance.fecha,
            Attendance.estado
        ).join(Student).filter(Attendance.curso_id == course_id)
        
        if fecha_inicio:
            try:
                fecha_inicio_obj = datetime.strptime(fecha_inicio, '%Y-%m-%d').date()
                query = query.filter(Attendance.fecha >= fecha_inicio_obj)
            except ValueError:
                return jsonify({'error': 'Formato de fecha de inicio inválido. Use YYYY-MM-DD'}), 400
        
        if fecha_fin:
            try:
                fecha_fin_obj = datetime.strptime(fecha_fin, '%Y-%m-%d').date()
                query = query.filter(Attendance.fecha <= fecha_fin_obj)
            except ValueError:
                return jsonify({'error': 'Formato de fecha de fin inválido. Use YYYY-MM-DD'}), 400
        
        attendances = query.order_by(Student.apellidos, Student.nombres, Attendance.fecha).all()
        
        # Organizar datos por estudiante
        students_attendance = {}
        for attendance in attendances:
            student_key = f"{attendance.nombres} {attendance.apellidos}"
            if student_key not in students_attendance:
                students_attendance[student_key] = {
                    'estudiante_id': attendance.estudiante_id,
                    'nombre': student_key,
                    'attendances': [],
                    'statistics': {
                        'total': 0,
                        'present': 0,
                        'absent': 0,
                        'late': 0,
                        'percentage': 0
                    }
                }
            
            students_attendance[student_key]['attendances'].append({
                'fecha': attendance.fecha.isoformat(),
                'estado': attendance.estado
            })
            
            # Actualizar estadísticas
            stats = students_attendance[student_key]['statistics']
            stats['total'] += 1
            if attendance.estado == 'Presente':
                stats['present'] += 1
            elif attendance.estado == 'Ausente':
                stats['absent'] += 1
            elif attendance.estado == 'Tardanza':
                stats['late'] += 1
        
        # Calcular porcentajes
        for student_data in students_attendance.values():
            stats = student_data['statistics']
            if stats['total'] > 0:
                stats['percentage'] = round((stats['present'] / stats['total']) * 100, 2)
        
        return jsonify({
            'course': course.to_dict(),
            'period': {
                'fecha_inicio': fecha_inicio,
                'fecha_fin': fecha_fin
            },
            'students_attendance': list(students_attendance.values())
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/dashboard/statistics', methods=['GET'])
@jwt_required()
def get_dashboard_statistics():
    """Obtener estadísticas generales para el dashboard"""
    try:
        if not check_admin_or_teacher_role():
            return jsonify({'error': 'Acceso denegado'}), 403
        
        # Contar totales
        total_students = Student.query.count()
        total_teachers = db.session.query(User).join(User.role).filter(
            db.text("roles.nombre_rol = 'Docente'")
        ).count()
        total_courses = Course.query.count()
        total_subjects = Subject.query.count()
        
        # Asistencia de hoy
        today = datetime.now().date()
        today_attendances = Attendance.query.filter_by(fecha=today).all()
        present_today = len([a for a in today_attendances if a.estado == 'Presente'])
        absent_today = len([a for a in today_attendances if a.estado == 'Ausente'])
        
        # Calificaciones recientes (últimos 7 días)
        week_ago = today - timedelta(days=7)
        recent_grades = Grade.query.filter(Grade.fecha_registro >= week_ago).count()
        
        return jsonify({
            'totals': {
                'students': total_students,
                'teachers': total_teachers,
                'courses': total_courses,
                'subjects': total_subjects
            },
            'today_attendance': {
                'present': present_today,
                'absent': absent_today,
                'total': len(today_attendances)
            },
            'recent_activity': {
                'grades_this_week': recent_grades
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

