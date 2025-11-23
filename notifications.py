from abc import ABC, abstractmethod
from typing import List

# INTERFACES SEGREGADAS
class Notificacion(ABC):
    @abstractmethod
    def enviar(self, mensaje: str) -> bool:
        pass

class NotificacionConPrioridad(ABC):
    @abstractmethod
    def establecer_prioridad(self, prioridad: str):
        pass

# IMPLEMENTACIONES CON SINGLE RESPONSIBILITY
class EmailNotificacion(Notificacion):
    def __init__(self, destinatario: str):
        self.destinatario = destinatario
    
    def enviar(self, mensaje: str) -> bool:
        print(f"Email a {self.destinatario}: {mensaje}")
        return True

class SMSNotificacion(Notificacion):
    def __init__(self, telefono: str):
        self.telefono = telefono
    
    def enviar(self, mensaje: str) -> bool:
        print(f"SMS a {self.telefono}: {mensaje}")
        return True

# EXTENSION SIN MODIFICAR (OPEN/CLOSED)
class EmailPrioritario(EmailNotificacion, NotificacionConPrioridad):
    def establecer_prioridad(self, prioridad: str):
        self.prioridad = prioridad
    
    def enviar(self, mensaje: str) -> bool:
        prioridad = getattr(self, 'prioridad', 'normal')
        print(f"EMAIL URGENTE ({prioridad}) a {self.destinatario}: {mensaje}")
        return True

# SUSTITUIBLE (LISKOV SUBSTITUTION)
class PushNotificacion(Notificacion):
    def __init__(self, dispositivo: str):
        self.dispositivo = dispositivo
    
    def enviar(self, mensaje: str) -> bool:
        print(f"Push a {self.dispositivo}: {mensaje}")
        return True

# PATRÓN FACTORY
class FabricaNotificaciones:
    @staticmethod
    def crear(tipo: str, destino: str) -> Notificacion:
        if tipo == "email":
            return EmailNotificacion(destino)
        elif tipo == "sms":
            return SMSNotificacion(destino)
        elif tipo == "push":
            return PushNotificacion(destino)
        elif tipo == "email_prioritario":
            return EmailPrioritario(destino)
        raise ValueError(f"Tipo no soportado: {tipo}")

# SERVICIO CON INYECCIÓN DE DEPENDENCIAS
class ServicioNotificaciones:
    def __init__(self, notificaciones: List[Notificacion]):  # INYECCIÓN
        self.notificaciones = notificaciones
    
    def enviar_todas(self, mensaje: str):
        for notificacion in self.notificaciones:
            notificacion.enviar(mensaje)

# PATRÓN OBSERVER
class ObservadorNotificaciones:
    def __init__(self):
        self.observadores = []
    
    def agregar_observador(self, observador):
        self.observadores.append(observador)
    
    def notificar_observadores(self, mensaje: str):
        for observador in self.observadores:
            observador.actualizar(mensaje)

class LoggerObservador:
    def actualizar(self, mensaje: str):
        print(f"LOG: Notificación enviada - {mensaje}")