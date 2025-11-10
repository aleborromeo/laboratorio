from django.contrib import admin
from .models import Muestra, HistorialEstado, Reactivo, UsoReactivo, AnalisisMensual

@admin.register(Muestra)
class MuestraAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'cliente', 'tipo_analisis', 'estado', 'fecha_registro']
    list_filter = ['estado', 'fecha_registro']
    search_fields = ['codigo', 'cliente', 'tipo_analisis']
    date_hierarchy = 'fecha_registro'

@admin.register(HistorialEstado)
class HistorialEstadoAdmin(admin.ModelAdmin):
    list_display = ['muestra', 'estado', 'fecha_cambio']
    list_filter = ['estado', 'fecha_cambio']
    date_hierarchy = 'fecha_cambio'

@admin.register(Reactivo)
class ReactivoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'codigo', 'cantidad_actual', 'unidad_medida', 'estado_stock']
    list_filter = ['unidad_medida']
    search_fields = ['nombre', 'codigo', 'proveedor']

@admin.register(UsoReactivo)
class UsoReactivoAdmin(admin.ModelAdmin):
    list_display = ['reactivo', 'muestra', 'cantidad_usada', 'fecha_uso']
    list_filter = ['fecha_uso']
    date_hierarchy = 'fecha_uso'

@admin.register(AnalisisMensual)
class AnalisisMensualAdmin(admin.ModelAdmin):
    list_display = ['mes', 'anio', 'total_analisis', 'ingresos_total', 'gastos_reactivos']
    list_filter = ['anio', 'mes']