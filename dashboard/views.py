from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.db import models
from datetime import datetime, timedelta
from .models import Muestra, Reactivo, UsoReactivo, AnalisisMensual, HistorialEstado

def home(request):
    """Vista principal del dashboard"""
    total_muestras = Muestra.objects.count()
    muestras_pendientes = Muestra.objects.exclude(estado='entregado').count()
    
    # Corregir la consulta de reactivos críticos
    reactivos_criticos = Reactivo.objects.filter(
        cantidad_actual__lte=models.F('stock_minimo')
    ).count()
    
    mes_actual = timezone.now().month
    anio_actual = timezone.now().year
    analisis_mes = AnalisisMensual.objects.filter(mes=mes_actual, anio=anio_actual).first()
    
    context = {
        'total_muestras': total_muestras,
        'muestras_pendientes': muestras_pendientes,
        'reactivos_criticos': reactivos_criticos,
        'analisis_mes': analisis_mes,
    }
    return render(request, 'dashboard/home.html', context)


def seguimiento_muestras(request):
    """Vista para seguimiento de muestras"""
    muestras = Muestra.objects.all()[:20]  # Últimas 20 muestras
    
    # Datos de ejemplo para el tracking
    muestras_con_historial = []
    for muestra in muestras:
        historial = HistorialEstado.objects.filter(muestra=muestra)
        muestras_con_historial.append({
            'muestra': muestra,
            'historial': historial
        })
    
    context = {
        'muestras': muestras_con_historial,
    }
    return render(request, 'dashboard/seguimiento_muestras.html', context)


def gestion_reactivos(request):
    """Vista para gestión de reactivos"""
    reactivos = Reactivo.objects.all()
    
    # Clasificar reactivos por estado
    reactivos_agotados = [r for r in reactivos if r.estado_stock() == 'agotado']
    reactivos_criticos = [r for r in reactivos if r.estado_stock() == 'critico']
    reactivos_bajos = [r for r in reactivos if r.estado_stock() == 'bajo']
    
    # Calcular uso en últimos 30 días
    fecha_inicio = timezone.now() - timedelta(days=30)
    usos_recientes = UsoReactivo.objects.filter(fecha_uso__gte=fecha_inicio)
    
    context = {
        'reactivos': reactivos,
        'reactivos_agotados': reactivos_agotados,
        'reactivos_criticos': reactivos_criticos,
        'reactivos_bajos': reactivos_bajos,
        'total_reactivos': reactivos.count(),
        'alertas_count': len(reactivos_agotados) + len(reactivos_criticos),
    }
    return render(request, 'dashboard/gestion_reactivos.html', context)


def reportes(request):
    """Vista para reportes gerenciales"""
    # Obtener datos de los últimos 6 meses
    analisis_mensuales = AnalisisMensual.objects.all()[:6]
    
    # Tipos de análisis más solicitados
    from django.db.models import Count
    analisis_populares = Muestra.objects.values('tipo_analisis').annotate(
        total=Count('id')
    ).order_by('-total')[:5]
    
    context = {
        'analisis_mensuales': analisis_mensuales,
        'analisis_populares': analisis_populares,
    }
    return render(request, 'dashboard/reportes.html', context)


def certificado(request, muestra_id):
    """Vista para mostrar certificado de análisis"""
    muestra = get_object_or_404(Muestra, id=muestra_id)
    context = {
        'muestra': muestra,
        'fecha_emision': timezone.now(),
    }
    return render(request, 'dashboard/certificado.html', context)