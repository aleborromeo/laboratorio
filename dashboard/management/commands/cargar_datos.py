# dashboard/management/commands/cargar_datos.py

from django.core.management.base import BaseCommand
from dashboard.models import Muestra, Reactivo, AnalisisMensual, HistorialEstado
from django.utils import timezone

class Command(BaseCommand):
    help = 'Carga datos de prueba en la base de datos'

    def handle(self, *args, **kwargs):
        self.stdout.write('🔄 Cargando datos de prueba...\n')

        # Limpiar datos existentes (opcional)
        # Muestra.objects.all().delete()
        # Reactivo.objects.all().delete()
        # AnalisisMensual.objects.all().delete()

        # ===== REACTIVOS =====
        reactivos_data = [
            {
                'nombre': 'Ácido Sulfúrico 98%',
                'codigo': 'REA-001',
                'cantidad_actual': 250.5,
                'unidad_medida': 'ml',
                'stock_minimo': 100.0,
                'proveedor': 'Química Industrial SAC',
                'ubicacion': 'Estante A-1'
            },
            {
                'nombre': 'Hidróxido de Sodio',
                'codigo': 'REA-002',
                'cantidad_actual': 45.0,
                'unidad_medida': 'ml',
                'stock_minimo': 100.0,
                'proveedor': 'Lab Perú EIRL',
                'ubicacion': 'Estante A-2'
            },
            {
                'nombre': 'Etanol 96%',
                'codigo': 'REA-003',
                'cantidad_actual': 0,
                'unidad_medida': 'L',
                'stock_minimo': 2.0,
                'proveedor': 'Química Industrial SAC',
                'ubicacion': 'Estante B-1'
            },
            {
                'nombre': 'Buffer pH 7.0',
                'codigo': 'REA-004',
                'cantidad_actual': 15.0,
                'unidad_medida': 'ml',
                'stock_minimo': 50.0,
                'proveedor': 'Merck Perú',
                'ubicacion': 'Estante C-1'
            },
            {
                'nombre': 'Agua Destilada',
                'codigo': 'REA-005',
                'cantidad_actual': 8.5,
                'unidad_medida': 'L',
                'stock_minimo': 10.0,
                'proveedor': 'Lab Perú EIRL',
                'ubicacion': 'Estante D-1'
            },
        ]

        for data in reactivos_data:
            reactivo, created = Reactivo.objects.get_or_create(
                codigo=data['codigo'], 
                defaults=data
            )
            if created:
                self.stdout.write(f"  ✅ Reactivo creado: {data['nombre']}")
            else:
                self.stdout.write(f"  ⚠️  Reactivo ya existe: {data['nombre']}")

        # ===== MUESTRAS =====
        muestras_data = [
            {
                'codigo': 'MUE-2024-001',
                'cliente': 'Universidad Nacional Mayor de San Marcos',
                'tipo_analisis': 'Análisis de Suelo Completo',
                'estado': 'en_analisis',
                'observaciones': 'Muestra de zona agrícola'
            },
            {
                'codigo': 'MUE-2024-002',
                'cliente': 'Empresa Agrícola del Norte SAC',
                'tipo_analisis': 'Análisis de pH y Conductividad',
                'estado': 'resultados_listos',
                'observaciones': 'Análisis urgente solicitado'
            },
            {
                'codigo': 'MUE-2024-003',
                'cliente': 'Instituto de Investigación Amazónica',
                'tipo_analisis': 'Análisis de Agua',
                'estado': 'registrada',
            },
            {
                'codigo': 'MUE-2024-004',
                'cliente': 'Cooperativa Cafetalera La Unión',
                'tipo_analisis': 'Análisis de Suelo para Café',
                'estado': 'pago_validado',
            },
            {
                'codigo': 'MUE-2024-005',
                'cliente': 'Gobierno Regional de Huánuco',
                'tipo_analisis': 'Análisis de Contaminantes en Agua',
                'estado': 'entregado',
            },
        ]

        muestras_creadas = []
        for data in muestras_data:
            muestra, created = Muestra.objects.get_or_create(
                codigo=data['codigo'], 
                defaults=data
            )
            if created:
                muestras_creadas.append(muestra)
                self.stdout.write(f"  ✅ Muestra creada: {data['codigo']}")
                
                # Crear historial de estados
                HistorialEstado.objects.create(
                    muestra=muestra,
                    estado=muestra.estado,
                    fecha_cambio=muestra.fecha_registro
                )
            else:
                self.stdout.write(f"  ⚠️  Muestra ya existe: {data['codigo']}")

        # ===== ANÁLISIS MENSUALES =====
        analisis_data = [
            {'mes': 10, 'anio': 2024, 'total_analisis': 45, 'ingresos_total': 15000.00, 'gastos_reactivos': 3500.00},
            {'mes': 9, 'anio': 2024, 'total_analisis': 38, 'ingresos_total': 12500.00, 'gastos_reactivos': 3200.00},
            {'mes': 8, 'anio': 2024, 'total_analisis': 42, 'ingresos_total': 14000.00, 'gastos_reactivos': 3800.00},
            {'mes': 7, 'anio': 2024, 'total_analisis': 35, 'ingresos_total': 11000.00, 'gastos_reactivos': 2900.00},
            {'mes': 6, 'anio': 2024, 'total_analisis': 40, 'ingresos_total': 13500.00, 'gastos_reactivos': 3300.00},
            {'mes': 5, 'anio': 2024, 'total_analisis': 32, 'ingresos_total': 10500.00, 'gastos_reactivos': 2700.00},
        ]

        for data in analisis_data:
            analisis, created = AnalisisMensual.objects.get_or_create(
                mes=data['mes'], 
                anio=data['anio'], 
                defaults=data
            )
            if created:
                self.stdout.write(f"  ✅ Análisis mensual creado: {data['mes']}/{data['anio']}")
            else:
                self.stdout.write(f"  ⚠️  Análisis mensual ya existe: {data['mes']}/{data['anio']}")

        self.stdout.write(self.style.SUCCESS('\n✨ ¡Datos de prueba cargados exitosamente!\n'))
        self.stdout.write(f'📊 Total de reactivos: {Reactivo.objects.count()}')
        self.stdout.write(f'🔬 Total de muestras: {Muestra.objects.count()}')
        self.stdout.write(f'📈 Total de análisis mensuales: {AnalisisMensual.objects.count()}')