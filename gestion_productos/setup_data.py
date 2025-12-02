import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_productos.settings')
django.setup()

from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from productos.models import Producto

def setup():
    print("Iniciando configuración de datos...")

    # 1. Crear Superusuario
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')
        print("Superusuario 'admin' creado (password: admin).")
    else:
        print("Superusuario 'admin' ya existe.")

    # 2. Crear Grupos
    admin_group, created = Group.objects.get_or_create(name='Administradores')
    manager_group, created = Group.objects.get_or_create(name='Gestores de Productos')
    print("Grupos creados/verificados.")

    # 3. Asignar Permisos
    content_type = ContentType.objects.get_for_model(Producto)
    
    # Permisos para Producto: add, change, delete, view
    permissions = Permission.objects.filter(content_type=content_type)
    
    # Administradores: Todos los permisos
    admin_group.permissions.set(permissions)
    
    # Gestores: Solo add, change, view (NO delete)
    manager_permissions = permissions.exclude(codename='delete_producto')
    manager_group.permissions.set(manager_permissions)
    
    print("Permisos asignados a los grupos.")

    # 4. Crear Usuarios de Prueba
    def create_user(username, password, group):
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username, 'user@example.com', password)
            user.groups.add(group)
            # Habilitar acceso al admin (is_staff) para que puedan loguearse
            user.is_staff = True 
            user.save()
            print(f"Usuario '{username}' creado y asignado a '{group.name}'.")
        else:
            print(f"Usuario '{username}' ya existe.")

    create_user('manager1', 'manager123', manager_group)
    
    # Usuario normal sin grupo (o con grupo sin permisos, según se requiera)
    # En este caso, crearemos un usuario 'user1' sin permisos especiales sobre productos
    if not User.objects.filter(username='user1').exists():
        user = User.objects.create_user('user1', 'user@example.com', 'user123')
        user.is_staff = True # Para que pueda entrar al admin y ver que NO tiene permisos
        user.save()
        print("Usuario 'user1' creado (sin grupo).")
    else:
        print("Usuario 'user1' ya existe.")

    print("Configuración completada exitosamente.")

if __name__ == '__main__':
    setup()
