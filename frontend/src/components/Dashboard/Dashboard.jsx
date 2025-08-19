import React, { useState, useEffect } from 'react';
import { useAuth } from '../../contexts/AuthContext';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { 
  Users, 
  GraduationCap, 
  UserCheck, 
  BookOpen, 
  TrendingUp, 
  Calendar,
  Award,
  AlertTriangle
} from 'lucide-react';
import axios from 'axios';

const Dashboard = () => {
  const { user } = useAuth();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await axios.get('http://localhost:5000/api/reports/dashboard/statistics');
        setStats(response.data);
      } catch (error) {
        console.error('Error al cargar estadísticas:', error);
      } finally {
        setLoading(false);
      }
    };

    if (user?.rol === 'Administrador' || user?.rol === 'Docente') {
      fetchStats();
    } else {
      setLoading(false);
    }
  }, [user]);

  const getGreeting = () => {
    const hour = new Date().getHours();
    if (hour < 12) return 'Buenos días';
    if (hour < 18) return 'Buenas tardes';
    return 'Buenas noches';
  };

  const StatCard = ({ title, value, icon: Icon, description, color = 'blue' }) => (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
        <CardTitle className="text-sm font-medium">{title}</CardTitle>
        <Icon className={`h-4 w-4 text-${color}-600`} />
      </CardHeader>
      <CardContent>
        <div className="text-2xl font-bold">{value}</div>
        {description && (
          <p className="text-xs text-muted-foreground">{description}</p>
        )}
      </CardContent>
    </Card>
  );

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Welcome Section */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 rounded-lg p-6 text-white">
        <h1 className="text-3xl font-bold mb-2">
          {getGreeting()}, {user?.nombre_usuario}
        </h1>
        <p className="text-blue-100">
          Bienvenido al Sistema de Gestión de Colegio Rural San José
        </p>
        <div className="mt-4 flex items-center space-x-4 text-sm">
          <span className="bg-blue-500 px-3 py-1 rounded-full">
            Rol: {user?.rol}
          </span>
          <span className="bg-blue-500 px-3 py-1 rounded-full">
            {new Date().toLocaleDateString('es-ES', { 
              weekday: 'long', 
              year: 'numeric', 
              month: 'long', 
              day: 'numeric' 
            })}
          </span>
        </div>
      </div>

      {/* Statistics Cards - Solo para Admin y Docentes */}
      {(user?.rol === 'Administrador' || user?.rol === 'Docente') && stats && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <StatCard
            title="Total Estudiantes"
            value={stats.totals.students}
            icon={GraduationCap}
            description="Estudiantes registrados"
            color="blue"
          />
          <StatCard
            title="Total Docentes"
            value={stats.totals.teachers}
            icon={UserCheck}
            description="Docentes activos"
            color="green"
          />
          <StatCard
            title="Total Cursos"
            value={stats.totals.courses}
            icon={BookOpen}
            description="Cursos disponibles"
            color="purple"
          />
          <StatCard
            title="Materias"
            value={stats.totals.subjects}
            icon={Award}
            description="Materias registradas"
            color="orange"
          />
        </div>
      )}

      {/* Today's Attendance - Solo para Admin y Docentes */}
      {(user?.rol === 'Administrador' || user?.rol === 'Docente') && stats && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <Calendar className="h-5 w-5 text-green-600" />
                <span>Asistencia de Hoy</span>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Presentes:</span>
                  <span className="font-semibold text-green-600">
                    {stats.today_attendance.present}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Ausentes:</span>
                  <span className="font-semibold text-red-600">
                    {stats.today_attendance.absent}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Total:</span>
                  <span className="font-semibold">
                    {stats.today_attendance.total}
                  </span>
                </div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <TrendingUp className="h-5 w-5 text-blue-600" />
                <span>Actividad Reciente</span>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                <div className="flex justify-between">
                  <span className="text-sm text-gray-600">Calificaciones esta semana:</span>
                  <span className="font-semibold text-blue-600">
                    {stats.recent_activity.grades_this_week}
                  </span>
                </div>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle className="flex items-center space-x-2">
                <AlertTriangle className="h-5 w-5 text-yellow-600" />
                <span>Alertas</span>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                <p className="text-sm text-gray-600">
                  No hay alertas pendientes
                </p>
              </div>
            </CardContent>
          </Card>
        </div>
      )}

      {/* Quick Actions */}
      <Card>
        <CardHeader>
          <CardTitle>Acciones Rápidas</CardTitle>
          <CardDescription>
            Accede rápidamente a las funciones más utilizadas
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {user?.rol === 'Administrador' && (
              <>
                <button className="p-4 border rounded-lg hover:bg-gray-50 transition-colors">
                  <Users className="h-8 w-8 text-blue-600 mx-auto mb-2" />
                  <p className="text-sm font-medium">Gestionar Usuarios</p>
                </button>
                <button className="p-4 border rounded-lg hover:bg-gray-50 transition-colors">
                  <GraduationCap className="h-8 w-8 text-green-600 mx-auto mb-2" />
                  <p className="text-sm font-medium">Nuevo Estudiante</p>
                </button>
              </>
            )}
            {(user?.rol === 'Administrador' || user?.rol === 'Docente') && (
              <>
                <button className="p-4 border rounded-lg hover:bg-gray-50 transition-colors">
                  <Calendar className="h-8 w-8 text-purple-600 mx-auto mb-2" />
                  <p className="text-sm font-medium">Tomar Asistencia</p>
                </button>
                <button className="p-4 border rounded-lg hover:bg-gray-50 transition-colors">
                  <Award className="h-8 w-8 text-orange-600 mx-auto mb-2" />
                  <p className="text-sm font-medium">Registrar Notas</p>
                </button>
              </>
            )}
          </div>
        </CardContent>
      </Card>

      {/* Recent Activity */}
      <Card>
        <CardHeader>
          <CardTitle>Actividad Reciente</CardTitle>
          <CardDescription>
            Últimas acciones realizadas en el sistema
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="flex items-center space-x-4">
              <div className="bg-blue-100 p-2 rounded-full">
                <Users className="h-4 w-4 text-blue-600" />
              </div>
              <div className="flex-1">
                <p className="text-sm font-medium">Sistema iniciado</p>
                <p className="text-xs text-gray-500">Hace unos momentos</p>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              <div className="bg-green-100 p-2 rounded-full">
                <GraduationCap className="h-4 w-4 text-green-600" />
              </div>
              <div className="flex-1">
                <p className="text-sm font-medium">Base de datos inicializada</p>
                <p className="text-xs text-gray-500">Hace unos momentos</p>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

export default Dashboard;

