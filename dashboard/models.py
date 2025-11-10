from django.db import models
from django.utils import timezone

class Muestra(models.Model):
    ESTADOS = [
        ('registrada', 'Solicitud Registrada'),
        ('pago_validado', 'Pago Validado'),
        ('recibida', 'Muestra Recibida'),
        ('en_analisis', 'En Análisis'),
        ('resultados_listos', 'Resultados Listos'),
        ('entregado', 'Entregado'),
    ]
    
    codigo = models.CharField(max_length=50, unique=True)
    cliente = models.CharField(max_length=200)
    tipo_analisis = models.CharField(max_length=200)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='registrada')
    fecha_registro = models.DateTimeField(default=timezone.now)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    observaciones = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Muestra'
        verbose_name_plural = 'Muestras'
        ordering = ['-fecha_registro']
    
    def __str__(self):
        return f"{self.codigo} - {self.cliente}"


class HistorialEstado(models.Model):
    muestra = models.ForeignKey(Muestra, on_delete=models.CASCADE, related_name='historial')
    estado = models.CharField(max_length=20)
    fecha_cambio = models.DateTimeField(default=timezone.now)
    observaciones = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Historial de Estado'
        verbose_name_plural = 'Historial de Estados'
        ordering = ['fecha_cambio']
    
    def __str__(self):
        return f"{self.muestra.codigo} - {self.estado} - {self.fecha_cambio}"


class Reactivo(models.Model):
    nombre = models.CharField(max_length=200)
    codigo = models.CharField(max_length=50, unique=True)
    cantidad_actual = models.FloatField(default=0)
    unidad_medida = models.CharField(max_length=50)
    stock_minimo = models.FloatField(default=10)
    fecha_vencimiento = models.DateField(null=True, blank=True)
    proveedor = models.CharField(max_length=200, blank=True)
    ubicacion = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name = 'Reactivo'
        verbose_name_plural = 'Reactivos'
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.codigo})"
    
    def estado_stock(self):
        if self.cantidad_actual <= 0:
            return 'agotado'
        elif self.cantidad_actual <= self.stock_minimo:
            return 'critico'
        elif self.cantidad_actual <= self.stock_minimo * 1.5:
            return 'bajo'
        return 'normal'


class UsoReactivo(models.Model):
    reactivo = models.ForeignKey(Reactivo, on_delete=models.CASCADE, related_name='usos')
    muestra = models.ForeignKey(Muestra, on_delete=models.CASCADE, related_name='reactivos_usados')
    cantidad_usada = models.FloatField()
    fecha_uso = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = 'Uso de Reactivo'
        verbose_name_plural = 'Uso de Reactivos'
        ordering = ['-fecha_uso']
    
    def __str__(self):
        return f"{self.reactivo.nombre} - {self.cantidad_usada} - {self.muestra.codigo}"


class AnalisisMensual(models.Model):
    mes = models.IntegerField()
    anio = models.IntegerField()
    total_analisis = models.IntegerField(default=0)
    ingresos_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    gastos_reactivos = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    class Meta:
        verbose_name = 'Análisis Mensual'
        verbose_name_plural = 'Análisis Mensuales'
        unique_together = ['mes', 'anio']
        ordering = ['-anio', '-mes']
    
    def __str__(self):
        return f"{self.mes}/{self.anio} - {self.total_analisis} análisis"