from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Permisos del Portal', {
            'fields': (
                'rol',
                'acceso_inventario',
                'acceso_incidencias',
            )
        }),
    )

    list_display = (
        'username',
        'first_name',
        'last_name',
        'rol',
        'acceso_inventario',
        'acceso_incidencias',
        'is_active',
    )

    list_filter = ('rol', 'is_active')
