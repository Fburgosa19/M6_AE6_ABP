# Plataforma de Gestión de Productos - M6_AE6

## Descripción
Sistema de gestión de productos con Django que implementa diferentes niveles de acceso mediante grupos y permisos.

## Estructura del Proyecto
```
gestion_productos/
├── gestion_productos/      # Configuración del proyecto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── productos/              # Aplicación de productos
│   ├── models.py          # Modelo Producto
│   ├── admin.py           # Registro en admin
│   └── ...
├── setup_data.py          # Script de configuración automática
├── manage.py
└── .gitignore
```

## Instalación y Configuración

### 1. Crear entorno virtual (opcional pero recomendado)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 2. Instalar Django
```bash
pip install django
```

### 3. Ejecutar migraciones
```bash
cd gestion_productos
python manage.py makemigrations
python manage.py migrate
```

### 4. Configurar usuarios y permisos
```bash
python setup_data.py
```

Este script crea automáticamente:
- **Superusuario**: `admin` / `admin`
- **Grupos**:
  - `Administradores`: Todos los permisos sobre productos
  - `Gestores de Productos`: Solo agregar, modificar y ver productos (NO eliminar)
- **Usuarios de prueba**:
  - `manager1` / `manager123` (Gestor de Productos)
  - `user1` / `user123` (Sin permisos especiales)

### 5. Iniciar servidor
```bash
python manage.py runserver
```

Acceder a: `http://127.0.0.1:8000/admin/`

## Usuarios y Credenciales

| Usuario | Contraseña | Rol | Permisos |
|---------|-----------|-----|----------|
| admin | admin | Superusuario | Todos |
| manager1 | manager123 | Gestor de Productos | Agregar, Modificar, Ver |
| user1 | user123 | Usuario Normal | Solo ver (limitado) |

## Modelo Producto

```python
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
```

## Verificación de Permisos

1. **Como Admin**: Puede crear, editar, ver y **eliminar** productos
2. **Como Manager1**: Puede crear, editar y ver productos, pero **NO eliminar**
3. **Como User1**: Acceso limitado o denegado según configuración

## Notas Importantes

- El archivo `.gitignore` está configurado para excluir archivos sensibles (db.sqlite3, __pycache__, etc.)
- Todos los usuarios de prueba tienen `is_staff=True` para poder acceder al admin
- Los permisos se gestionan mediante grupos de Django
