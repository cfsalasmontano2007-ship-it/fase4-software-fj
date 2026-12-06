"""Registro persistente de errores en registro.log."""

import logging
from pathlib import Path

_logger = logging.getLogger("software_fj")
_logger.setLevel(logging.ERROR)
_logger.propagate = False

if not _logger.handlers:
    _handler = logging.FileHandler(
        Path(__file__).with_name("registro.log"), encoding="utf-8"
    )
    _handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    )
    _logger.addHandler(_handler)


def registrar_error(mensaje):
    """Guarda un error sin detener el programa."""
    _logger.error("%s", mensaje)
