
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario


class UsuarioCrearForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'rol',
            'acceso_inventario',
            'acceso_incidencias',
        ]


class UsuarioEditarForm(forms.ModelForm):
    nueva_contrasena = forms.CharField(
        required=False,
        label='Nueva contraseña',
        widget=forms.PasswordInput,
        help_text='Déjala vacía si no deseas cambiarla.'
    )

    class Meta:
        model = Usuario
        fields = [
            'first_name',
            'last_name',
            'email',
            'rol',
            'acceso_inventario',
            'acceso_incidencias',
            'is_active',
        ]

    def save(self, commit=True):
        usuario = super().save(commit=False)
        password = self.cleaned_data.get('nueva_contrasena')

        if password:
            usuario.set_password(password)

        if commit:
            usuario.save()

        return usuario
