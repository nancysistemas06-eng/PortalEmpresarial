
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .models import Usuario
from .forms import UsuarioCrearForm, UsuarioEditarForm


def es_admin(user):
    return user.is_authenticated and (
        user.is_superuser or getattr(user, 'rol', None) == 'ADMIN'
    )


admin_requerido = user_passes_test(es_admin)


def inicio(request):
    if request.user.is_authenticated:
        return redirect('panel')

    return render(request, 'portal/inicio.html')


@login_required
def panel(request):
    return render(request, 'portal/panel.html')


@login_required
@admin_requerido
def usuarios_lista(request):
    usuarios = Usuario.objects.all().order_by('username')

    return render(request, 'portal/usuarios_lista.html', {
        'usuarios': usuarios,
    })


@login_required
@admin_requerido
def usuario_crear(request):
    if request.method == 'POST':
        form = UsuarioCrearForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Usuario creado correctamente.'
            )
            return redirect('usuarios_lista')
    else:
        form = UsuarioCrearForm()

    return render(request, 'portal/usuario_form.html', {
        'form': form,
        'titulo': 'Crear usuario',
    })


@login_required
@admin_requerido
def usuario_editar(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)

    # Un ADMIN normal no puede modificar al superadministrador.
    if usuario.is_superuser and not request.user.is_superuser:
        messages.error(
            request,
            'No puedes modificar una cuenta superadministradora.'
        )
        return redirect('usuarios_lista')

    if request.method == 'POST':
        form = UsuarioEditarForm(
            request.POST,
            instance=usuario
        )

        if form.is_valid():
            usuario_editado = form.save(commit=False)

            # Un ADMIN normal no puede cambiar su propio rol
            # ni desactivar su propia cuenta.
            if (
                usuario.pk == request.user.pk
                and not request.user.is_superuser
            ):
                usuario_editado.rol = request.user.rol
                usuario_editado.is_active = request.user.is_active

            usuario_editado.save()

            messages.success(
                request,
                'Usuario actualizado correctamente.'
            )
            return redirect('usuarios_lista')

    else:
        form = UsuarioEditarForm(instance=usuario)

    return render(request, 'portal/usuario_form.html', {
        'form': form,
        'titulo': 'Editar usuario',
        'usuario': usuario,
    })
