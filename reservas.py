"""Reservas y sus transiciones de estado."""

from clientes import Cliente
from excepciones import ErrorReserva
from registro_errores import registrar_error
from servicios import Servicio


class Reserva:
    PENDIENTE = "PENDIENTE"
    CONFIRMADA = "CONFIRMADA"
    CANCELADA = "CANCELADA"
    PROCESADA = "PROCESADA"

    def __init__(self, identificador, cliente, servicio, duracion, cantidad=1):
        if not isinstance(identificador, str) or not identificador.strip():
            raise ErrorReserva("El identificador de la reserva no es válido.")
        if not isinstance(cliente, Cliente):
            raise ErrorReserva("La reserva debe estar asociada a un cliente válido.")
        if not isinstance(servicio, Servicio):
            raise ErrorReserva("La reserva debe estar asociada a un servicio válido.")
        servicio.validar_parametros(duracion, cantidad)
        self.__identificador = identificador.strip().upper()
        self.__cliente = cliente
        self.__servicio = servicio
        self.__duracion = float(duracion)
        self.__cantidad = int(cantidad)
        self.__estado = self.PENDIENTE

    @property
    def identificador(self):
        return self.__identificador

    @property
    def cliente(self):
        return self.__cliente

    @property
    def servicio(self):
        return self.__servicio

    @property
    def estado(self):
        return self.__estado

    def _exigir_estado(self, esperado, accion):
        if self.__estado != esperado:
            mensaje = f"No se puede {accion} una reserva en estado {self.__estado}."
            registrar_error(mensaje)
            raise ErrorReserva(mensaje)

    def confirmar(self):
        self._exigir_estado(self.PENDIENTE, "confirmar")
        self.__estado = self.CONFIRMADA
        return "Reserva confirmada correctamente."

    def cancelar(self):
        self._exigir_estado(self.PENDIENTE, "cancelar")
        self.__estado = self.CANCELADA
        return "Reserva cancelada correctamente."

    def procesar(self):
        self._exigir_estado(self.CONFIRMADA, "procesar")
        try:
            total = self.__servicio.calcular_costo(self.__duracion, self.__cantidad)
        except (TypeError, ValueError) as error:
            registrar_error(f"No se pudo procesar {self.__identificador}: {error}")
            raise ErrorReserva("No fue posible procesar la reserva.") from error
        self.__estado = self.PROCESADA
        return total

    def mostrar_informacion(self):
        return (
            f"Reserva: {self.identificador} | Cliente: {self.cliente.identificador} | "
            f"Servicio: {self.servicio.nombre} | Estado: {self.estado}"
        )
