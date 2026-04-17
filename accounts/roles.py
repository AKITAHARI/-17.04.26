from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

class UserRoles:
    ADMIN = 'admin'
    MANAGER = 'manager'
    CLIENT = 'client'
    GUEST = 'guest'

def get_user_role(user):
    """Определяет роль пользователя"""
    if not user.is_authenticated:
        return UserRoles.GUEST
    
    if user.is_superuser:
        return UserRoles.ADMIN
    
    # Проверяем группы
    if user.groups.filter(name='Managers').exists():
        return UserRoles.MANAGER
    
    if user.groups.filter(name='Clients').exists():
        return UserRoles.CLIENT
    
    # По умолчанию - клиент для авторизованных пользователей
    return UserRoles.CLIENT

def role_required(allowed_roles):
    """Декоратор для проверки ролей"""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            user_role = get_user_role(request.user)
            if user_role not in allowed_roles:
                messages.error(request, 'У вас нет доступа к этой странице')
                return redirect('home')
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

def admin_required(view_func):
    """Декоратор для администратора"""
    return role_required([UserRoles.ADMIN])(view_func)

def manager_required(view_func):
    """Декоратор для менеджера"""
    return role_required([UserRoles.MANAGER, UserRoles.ADMIN])(view_func)

def client_required(view_func):
    """Декоратор для клиента"""
    return role_required([UserRoles.CLIENT, UserRoles.MANAGER, UserRoles.ADMIN])(view_func)