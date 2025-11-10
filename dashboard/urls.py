from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.home, name='home'),
    path('seguimiento/', views.seguimiento_muestras, name='seguimiento'),
    path('reactivos/', views.gestion_reactivos, name='reactivos'),
    path('reportes/', views.reportes, name='reportes'),
    path('certificado/<int:muestra_id>/', views.certificado, name='certificado'),
]