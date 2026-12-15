from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='portal/login.html',
            redirect_authenticated_user=True
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('panel/', views.panel, name='panel'),

    path(
        'usuarios/',
        views.usuarios_lista,
        name='usuarios_lista'
    ),

    path(
        'usuarios/crear/',
        views.usuario_crear,
        name='usuario_crear'
    ),

    path(
        'usuarios/editar/<int:pk>/',
        views.usuario_editar,
        name='usuario_editar'
    ),
]
