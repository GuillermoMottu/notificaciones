from notifications import (
    FabricaNotificaciones,
    ServicioNotificaciones,
    ObservadorNotificaciones,
    LoggerObservador
)

def main():
    print("=== SISTEMA DE NOTIFICACIONES ===\n")
    
    # PATRÓN FACTORY para crear notificaciones
    notificaciones = [
        FabricaNotificaciones.crear("email", "usuario@ejemplo.com"),
        FabricaNotificaciones.crear("sms", "+1234567890"),
        FabricaNotificaciones.crear("push", "device_123"),
        FabricaNotificaciones.crear("email_prioritario", "admin@empresa.com")
    ]
    
    # Configurar prioridad para email prioritario
    notificaciones[3].establecer_prioridad("alta")
    
    # PATRÓN OBSERVER
    observador = ObservadorNotificaciones()
    observador.agregar_observador(LoggerObservador())
    
    # INYECCIÓN DE DEPENDENCIAS
    servicio = ServicioNotificaciones(notificaciones)
    
    # Enviar notificaciones
    print("Enviando notificaciones...")
    servicio.enviar_todas("¡Mensaje importante!")
    
    # Notificar a observadores
    observador.notificar_observadores("Todas las notificaciones enviadas")
    
    print("\nSistema completado")

if __name__ == "__main__":
    main()