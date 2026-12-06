"""Clases comunes para las entidades del sistema."""

from abc import ABC, abstractmethod


class Entidad(ABC):
    """Entidad identificable con información imprimible."""

    def __init__(self, identificador):
        if not isinstance(identificador, str) or not identificador.strip():
            raise ValueError("El identificador debe ser un texto no vacío.")
        self._identificador = identificador.strip().upper()

    @property
    def identificador(self):
        return self._identificador

    @abstractmethod
    def mostrar_informacion(self):
        """Devuelve los datos de la entidad como texto."""
