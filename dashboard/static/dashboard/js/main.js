// ========================================
// MAIN.JS - Dashboard Laboratorio UNAS
// ========================================

document.addEventListener('DOMContentLoaded', function() {
    
    // ========================================
    // Búsqueda en Seguimiento de Muestras
    // ========================================
    const searchInput = document.getElementById('searchInput');
    if (searchInput) {
        searchInput.addEventListener('input', function(e) {
            const searchTerm = e.target.value.toLowerCase();
            const muestraCards = document.querySelectorAll('.muestra-card');
            
            muestraCards.forEach(card => {
                const text = card.textContent.toLowerCase();
                if (text.includes(searchTerm)) {
                    card.style.display = 'block';
                    card.style.animation = 'fadeIn 0.3s ease-out';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    }
    
    // ========================================
    // Tooltips Personalizados
    // ========================================
    const tooltipElements = document.querySelectorAll('[data-tooltip]');
    tooltipElements.forEach(element => {
        element.addEventListener('mouseenter', function(e) {
            const tooltip = document.createElement('div');
            tooltip.className = 'custom-tooltip';
            tooltip.textContent = this.getAttribute('data-tooltip');
            document.body.appendChild(tooltip);
            
            const rect = this.getBoundingClientRect();
            tooltip.style.position = 'absolute';
            tooltip.style.top = rect.top - tooltip.offsetHeight - 10 + 'px';
            tooltip.style.left = rect.left + (rect.width / 2) - (tooltip.offsetWidth / 2) + 'px';
        });
        
        element.addEventListener('mouseleave', function() {
            const tooltip = document.querySelector('.custom-tooltip');
            if (tooltip) {
                tooltip.remove();
            }
        });
    });
    
    // ========================================
    // Filtros de Reportes
    // ========================================
    const filterSelect = document.querySelector('.filter-select');
    if (filterSelect) {
        filterSelect.addEventListener('change', function(e) {
            console.log('Filtro seleccionado:', e.target.value);
            // Aquí se implementaría la lógica de filtrado
            // Por ahora solo muestra un mensaje
            showNotification('Filtro aplicado: ' + e.target.value);
        });
    }
    
    // ========================================
    // Notificaciones
    // ========================================
    function showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        notification.style.cssText = `
            position: fixed;
            top: 100px;
            right: 20px;
            background: var(--primary-color);
            color: white;
            padding: 15px 25px;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            z-index: 9999;
            animation: slideIn 0.3s ease-out;
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideOut 0.3s ease-out';
            setTimeout(() => {
                notification.remove();
            }, 300);
        }, 3000);
    }
    
    // ========================================
    // Highlight de Alertas Críticas
    // ========================================
    const criticalAlerts = document.querySelectorAll('.alert-danger, .reactivo-alert.alert-danger');
    criticalAlerts.forEach(alert => {
        setInterval(() => {
            alert.style.animation = 'pulse 0.5s';
            setTimeout(() => {
                alert.style.animation = '';
            }, 500);
        }, 5000);
    });
    
    // ========================================
    // Actualización de Timeline en Tiempo Real
    // ========================================
    function updateTimeline() {
        const activeItems = document.querySelectorAll('.timeline-item.active');
        activeItems.forEach(item => {
            const icon = item.querySelector('.timeline-icon');
            if (icon) {
                icon.style.transform = 'scale(1.1)';
                setTimeout(() => {
                    icon.style.transform = 'scale(1)';
                }, 500);
            }
        });
    }
    
    // Actualizar timeline cada 3 segundos
    setInterval(updateTimeline, 3000);
    
    // ========================================
    // Barras de Progreso Animadas
    // ========================================
    const progressBars = document.querySelectorAll('.progress-fill, .stock-bar-fill');
    const observerOptions = {
        threshold: 0.5
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const bar = entry.target;
                const width = bar.style.width;
                bar.style.width = '0';
                setTimeout(() => {
                    bar.style.width = width;
                }, 100);
            }
        });
    }, observerOptions);
    
    progressBars.forEach(bar => observer.observe(bar));
    
    // ========================================
    // Confirmar Acciones Importantes
    // ========================================
    const criticalButtons = document.querySelectorAll('.btn-danger');
    criticalButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!this.classList.contains('confirmed')) {
                e.preventDefault();
                this.textContent = '¿Confirmar?';
                this.classList.add('confirmed');
                
                setTimeout(() => {
                    this.classList.remove('confirmed');
                    this.innerHTML = '<i class="fas fa-shopping-cart"></i> Ordenar Compra';
                }, 3000);
            } else {
                showNotification('Acción confirmada', 'success');
            }
        });
    });
    
    // ========================================
    // Exportar Datos
    // ========================================
    const exportButtons = document.querySelectorAll('[data-export]');
    exportButtons.forEach(button => {
        button.addEventListener('click', function() {
            const format = this.getAttribute('data-export');
            showNotification(`Exportando datos en formato ${format.toUpperCase()}...`);
            // Aquí se implementaría la lógica de exportación real
        });
    });
    
    // ========================================
    // Actualización de Fecha y Hora en Tiempo Real
    // ========================================
    function updateDateTime() {
        const dateElements = document.querySelectorAll('[data-live-date]');
        dateElements.forEach(element => {
            const now = new Date();
            element.textContent = now.toLocaleString('es-PE', {
                day: '2-digit',
                month: '2-digit',
                year: 'numeric',
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
        });
    }
    
    setInterval(updateDateTime, 1000);
    
    // ========================================
    // Resaltar Fila de Tabla al Hover
    // ========================================
    const tableRows = document.querySelectorAll('.reactivos-table tbody tr, .summary-table tbody tr');
    tableRows.forEach(row => {
        row.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.01)';
            this.style.boxShadow = '0 2px 8px rgba(0,0,0,0.1)';
        });
        
        row.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
            this.style.boxShadow = 'none';
        });
    });
    
    // ========================================
    // Imprimir Certificado
    // ========================================
    const printButtons = document.querySelectorAll('[onclick*="print"]');
    printButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            window.print();
        });
    });
    
    // ========================================
    // Validación de Código de Verificación
    // ========================================
    const verificationCode = document.querySelector('.verification-code');
    if (verificationCode) {
        verificationCode.style.cursor = 'pointer';
        verificationCode.addEventListener('click', function() {
            const code = this.textContent;
            navigator.clipboard.writeText(code).then(() => {
                showNotification('Código copiado al portapapeles', 'success');
            });
        });
    }
    
    console.log('Dashboard Laboratorio UNAS cargado correctamente');
});

// ========================================
// Animaciones CSS para JavaScript
// ========================================
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
    
    .custom-tooltip {
        background: rgba(0, 0, 0, 0.8);
        color: white;
        padding: 8px 12px;
        border-radius: 4px;
        font-size: 0.85rem;
        z-index: 10000;
        pointer-events: none;
    }
`;
document.head.appendChild(style);