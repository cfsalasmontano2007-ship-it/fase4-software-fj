"""Gestión de clientes."""

import re

from entidades import Entidad
from excepciones import ErrorCliente


class Cliente(Entidad):
    def __init__(self, identificador, nombre, correo, telefono):
        super().__init__(identificador)
        if not isinstance(nombre, str) or not nombre.strip():
            raise ErrorCliente("El nombre del cliente no puede estar vacío.")
        if not isinstance(correo, str) or not re.fullmatch(
            r"[^\s@]+@[^\s@]+\.[^\s@]+", correo.strip()
        ):
            raise ErrorCliente("El correo electrónico no tiene un formato válido.")
        if not isinstance(telefono, str) or not telefono.strip():
            raise ErrorCliente("El teléfono no puede estar vacío.")

        self.__nombre = nombre.strip()
        self.__correo = correo.strip()
        self.__telefono = telefono.strip()

    @property
    def nombre(self):
        return self.__nombre

    def mostrar_informacion(self):
        return (
            f"Identificador: {self.identificador}\n"
            f"Nombre: {self.__nombre}\n"
            f"Correo: {self.__correo}\n"
            f"Teléfono: {self.__telefono}"
        )
