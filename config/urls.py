"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin
from django.urls import path, include
from apps.usuarios import views as usuarios_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', usuarios_views.redireccion_inicio, name='inicio'),

    # Autenticación de usuarios
    path('cuentas/', include('django.contrib.auth.urls')),

    # Módulos del sistema
    path('encuestas/', include('apps.encuestas.urls')),
    path('oportunidades/', include('apps.oportunidades.urls')),
    path('empresas/', include('apps.empresas.urls')),
    path('egresados/', include('apps.egresados.urls')),
    path('programas/', include('apps.programas.urls')),
    path('seguimiento/', include('apps.seguimiento.urls')),
    path('reportes/', include('apps.reportes.urls')),
    path('notificaciones/', include('apps.notificaciones.urls')),
    path('', usuarios_views.redireccion_inicio, name='inicio'),
    path('usuarios/', include('apps.usuarios.urls')),
]
