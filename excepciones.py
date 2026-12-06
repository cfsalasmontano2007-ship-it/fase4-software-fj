"""Excepciones propias del sistema Software FJ."""


class ErrorSistema(Exception):
    """Error base para los problemas previstos de la aplicación."""


class ErrorCliente(ErrorSistema, ValueError):
    """Datos de cliente inválidos o duplicados."""


class ErrorServicio(ErrorSistema, ValueError):
    """Datos de servicio inválidos o duplicados."""


class ErrorReserva(ErrorSistema, ValueError):
    """Problema al crear o cambiar el estado de una reserva."""
