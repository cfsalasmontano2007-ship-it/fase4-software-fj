"""Servicios disponibles y cálculo polimórfico de sus costos."""

from abc import ABC, abstractmethod

from excepciones import ErrorServicio


def _numero_positivo(valor, etiqueta):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ErrorServicio(f"{etiqueta} debe ser numérico.")
    if valor <= 0:
        raise ErrorServicio(f"{etiqueta} debe ser mayor que cero.")


class Servicio(ABC):
    """Servicio base. El costo acepta duración y, opcionalmente, unidades."""

    def __init__(self, nombre, tarifa_base):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ErrorServicio("El nombre del servicio no puede estar vacío.")
        _numero_positivo(tarifa_base, "La tarifa base")
        self._nombre = nombre.strip()
        self._tarifa_base = float(tarifa_base)

    @property
    def nombre(self):
        return self._nombre

    @property
    def tarifa_base(self):
        return self._tarifa_base

    @abstractmethod
    def validar_parametros(self, duracion, cantidad=1):
        """Valida duración y cantidad para el servicio concreto."""

    @abstractmethod
    def describir_servicio(self):
        """Devuelve una descripción legible del servicio."""

    def calcular_costo(self, duracion, cantidad=1):
        """Sobrecarga práctica: una duración o duración más unidades."""
        self.validar_parametros(duracion, cantidad)
        return self.tarifa_base * float(duracion) * int(cantidad)


class ReservaSala(Servicio):
    def __init__(self, nombre, tarifa_base, capacidad_personas):
        super().__init__(nombre, tarifa_base)
        if isinstance(capacidad_personas, bool) or not isinstance(capacidad_personas, int) or capacidad_personas <= 0:
            raise ErrorServicio("La capacidad debe ser un entero positivo.")
        self.__capacidad_personas = capacidad_personas

    def validar_parametros(self, duracion, cantidad=1):
        _numero_positivo(duracion, "La duración")
        _numero_positivo(cantidad, "La cantidad de salas")
        if int(cantidad) != cantidad:
            raise ErrorServicio("La cantidad de salas debe ser un número entero.")
        return True

    def calcular_costo(self, duracion, cantidad=1):
        self.validar_parametros(duracion, cantidad)
        return self.tarifa_base * float(duracion) * int(cantidad)

    def describir_servicio(self):
        return f"Reserva de sala: {self.nombre}. Capacidad: {self.__capacidad_personas} personas."


class AlquilerEquipo(Servicio):
    def __init__(self, nombre, tarifa_base, tipo_equipo):
        super().__init__(nombre, tarifa_base)
        if not isinstance(tipo_equipo, str) or not tipo_equipo.strip():
            raise ErrorServicio("Debe indicar el tipo de equipo.")
        self.__tipo_equipo = tipo_equipo.strip()

    def validar_parametros(self, duracion, cantidad=1):
        _numero_positivo(duracion, "La duración")
        _numero_positivo(cantidad, "La cantidad de equipos")
        if int(cantidad) != cantidad:
            raise ErrorServicio("La cantidad de equipos debe ser un número entero.")
        return True

    def calcular_costo(self, duracion, cantidad=1):
        self.validar_parametros(duracion, cantidad)
        return self.tarifa_base * float(duracion) * int(cantidad)

    def describir_servicio(self):
        return f"Alquiler de equipo: {self.nombre}. Tipo: {self.__tipo_equipo}."


class AsesoriaEspecializada(Servicio):
    def __init__(self, nombre, tarifa_base, especialidad):
        super().__init__(nombre, tarifa_base)
        if not isinstance(especialidad, str) or not especialidad.strip():
            raise ErrorServicio("Debe indicar la especialidad de la asesoría.")
        self.__especialidad = especialidad.strip()

    def validar_parametros(self, duracion, cantidad=1):
        _numero_positivo(duracion, "La duración")
        _numero_positivo(cantidad, "La cantidad de sesiones")
        if int(cantidad) != cantidad:
            raise ErrorServicio("La cantidad de sesiones debe ser un número entero.")
        return True

    def calcular_costo(self, duracion, cantidad=1):
        self.validar_parametros(duracion, cantidad)
        return self.tarifa_base * float(duracion) * int(cantidad)

    def describir_servicio(self):
        return f"Asesoría especializada: {self.nombre}. Especialidad: {self.__especialidad}."
