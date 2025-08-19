import React, { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../../contexts/AuthContext';
import { 
  GraduationCap, 
  LayoutDashboard, 
  Users, 
  UserCheck, 
  BookOpen, 
  ClipboardList, 
  Calendar, 
  BarChart3,
  ChevronLeft,
  ChevronRight
} from 'lucide-react';

const Sidebar = () => {
  const [collapsed, setCollapsed] = useState(false);
  const location = useLocation();
  const { user } = useAuth();

  const menuItems = [
    {
      path: '/dashboard',
      icon: LayoutDashboard,
      label: 'Dashboard',
      roles: ['Administrador', 'Docente', 'Estudiante', 'Apoderado']
    },
    {
      path: '/users',
      icon: Users,
      label: 'Usuarios',
      roles: ['Administrador']
    },
    {
      path: '/students',
      icon: GraduationCap,
      label: 'Estudiantes',
      roles: ['Administrador', 'Docente']
    },
    {
      path: '/teachers',
      icon: UserCheck,
      label: 'Docentes',
      roles: ['Administrador']
    },
    {
      path: '/courses',
      icon: BookOpen,
      label: 'Cursos',
      roles: ['Administrador', 'Docente']
    },
    {
      path: '/grades',
      icon: ClipboardList,
      label: 'Calificaciones',
      roles: ['Administrador', 'Docente', 'Estudiante', 'Apoderado']
    },
    {
      path: '/attendance',
      icon: Calendar,
      label: 'Asistencias',
      roles: ['Administrador', 'Docente', 'Estudiante', 'Apoderado']
    },
    {
      path: '/reports',
      icon: BarChart3,
      label: 'Reportes',
      roles: ['Administrador', 'Docente']
    }
  ];

  const filteredMenuItems = menuItems.filter(item => 
    item.roles.includes(user?.rol || '')
  );

  return (
    <div className={`bg-white shadow-lg transition-all duration-300 ${collapsed ? 'w-16' : 'w-64'}`}>
      {/* Header */}
      <div className="flex items-center justify-between p-4 border-b">
        {!collapsed && (
          <div className="flex items-center space-x-2">
            <div className="bg-blue-600 p-2 rounded-lg">
              <GraduationCap className="h-6 w-6 text-white" />
            </div>
            <div>
              <h1 className="text-lg font-bold text-gray-900">SGC</h1>
              <p className="text-xs text-gray-500">Sistema de Gestión</p>
            </div>
          </div>
        )}
        <button
          onClick={() => setCollapsed(!collapsed)}
          className="p-1 rounded-lg hover:bg-gray-100 transition-colors"
        >
          {collapsed ? (
            <ChevronRight className="h-5 w-5 text-gray-600" />
          ) : (
            <ChevronLeft className="h-5 w-5 text-gray-600" />
          )}
        </button>
      </div>

      {/* Navigation */}
      <nav className="mt-4">
        <ul className="space-y-1 px-3">
          {filteredMenuItems.map((item) => {
            const Icon = item.icon;
            const isActive = location.pathname === item.path;
            
            return (
              <li key={item.path}>
                <Link
                  to={item.path}
                  className={`flex items-center space-x-3 px-3 py-2 rounded-lg transition-colors ${
                    isActive
                      ? 'bg-blue-100 text-blue-700 border-r-2 border-blue-700'
                      : 'text-gray-700 hover:bg-gray-100'
                  }`}
                  title={collapsed ? item.label : ''}
                >
                  <Icon className={`h-5 w-5 ${isActive ? 'text-blue-700' : 'text-gray-500'}`} />
                  {!collapsed && (
                    <span className="font-medium">{item.label}</span>
                  )}
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>

      {/* User info */}
      {!collapsed && user && (
        <div className="absolute bottom-4 left-4 right-4">
          <div className="bg-gray-50 rounded-lg p-3">
            <div className="flex items-center space-x-2">
              <div className="bg-blue-600 rounded-full p-2">
                <span className="text-white text-sm font-medium">
                  {user.nombre_usuario?.charAt(0).toUpperCase()}
                </span>
              </div>
              <div className="flex-1 min-w-0">
                <p className="text-sm font-medium text-gray-900 truncate">
                  {user.nombre_usuario}
                </p>
                <p className="text-xs text-gray-500 truncate">
                  {user.rol}
                </p>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Sidebar;

