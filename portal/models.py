from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):

    class Roles(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrador'
        GERENCIA = 'GERENCIA', 'Gerencia'
        USUARIO = 'USUARIO', 'Usuario'

    rol = models.CharField(
        max_length=15,
        choices=Roles.choices,
        default=Roles.USUARIO,
        verbose_name='Rol'
    )

    acceso_inventario = models.BooleanField(
        default=False,
        verbose_name='Acceso a Inventario de Etiquetas'
    )

    acceso_incidencias = models.BooleanField(
        default=False,
        verbose_name='Acceso a Control de Incidencias'
    )

    def __str__(self):
        return f'{self.username} - {self.get_rol_display()}'
