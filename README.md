# Sistema Integral de Gestión — Software FJ

Aplicación de consola para administrar clientes, servicios y reservas. El proyecto usa programación orientada a objetos, herencia, encapsulamiento, polimorfismo, excepciones propias y registro de errores.

## Requisitos

- Python 3.10 o posterior.
- No requiere instalar paquetes externos.

## Ejecución

Abre una terminal en esta carpeta y ejecuta:

```console
python main.py
```

Los datos se guardan en memoria durante la sesión. Los errores quedan registrados en `registro.log`.

## Opciones del menú

1. Registrar cliente.
2. Consultar clientes.
3. Registrar un servicio (reserva de sala, alquiler de equipo o asesoría).
4. Consultar servicios.
5. Crear reserva pendiente.
6. Consultar reservas y estados.
7. Confirmar reserva pendiente.
8. Cancelar reserva pendiente.
9. Procesar reserva confirmada y calcular costo.
0. Salir.

Los códigos se normalizan a mayúsculas. Al crear reservas se puede omitir la cantidad para usar una unidad. El costo es tarifa por hora × duración × cantidad.

## Estructura

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Menú, validación de entradas y coordinación de operaciones. |
| `entidades.py` | Clase abstracta común para entidades identificables. |
| `clientes.py` | Datos y validaciones de clientes. |
| `servicios.py` | Clase base y servicios especializados con cálculo polimórfico. |
| `reservas.py` | Asociación cliente-servicio y flujo de estados de reserva. |
| `excepciones.py` | Excepciones propias del sistema. |
| `registro_errores.py` | Configuración del registro de errores. |
| `INFORME_FASE4_PLANTILLA.md` | Plantilla del informe académico; completar y exportar a PDF. |

## Programación orientada a objetos

`Entidad` y `Servicio` son clases abstractas. `Cliente` hereda de `Entidad`; `ReservaSala`, `AlquilerEquipo` y `AsesoriaEspecializada` heredan de `Servicio`. Cada tipo valida sus datos y describe su servicio. El cálculo de costos recibe duración y una cantidad opcional, permitiendo una o varias horas y unidades mediante parámetros opcionales (patrón de sobrecarga en Python).

Las reservas tienen los estados `PENDIENTE`, `CONFIRMADA`, `CANCELADA` y `PROCESADA`. Solo se puede confirmar o cancelar una reserva pendiente y solo se puede procesar una confirmada.

## Escenario de verificación manual

Para recopilar evidencias de operaciones correctas e incorrectas, inicia el programa y registra datos de prueba (no uses información personal real):

1. Registra cliente `C001` con nombre ficticio, correo de prueba y teléfono ficticio.
2. Muestra los clientes.
3. Intenta registrar de nuevo `C001` para observar el error de duplicado.
4. Registra servicio de sala `S001` con tarifa `50000` y capacidad `20`.
5. Muestra los servicios.
6. Crea reserva `R001` con `C001`, `S001`, duración `2` y cantidad `1`.
7. Intenta procesar `R001` antes de confirmarla; el sistema debe informar del estado inválido y continuar.
8. Muestra reservas.
9. Confirma `R001` y procésala; costo esperado: `$100.000`.
10. Crea reserva `R002` y cancélala; vuelve a mostrar reservas para revisar los estados.

Registra capturas de pantalla después de realizar el escenario. La ejecución de este escenario no se presenta como hecha hasta que se complete en el computador y se guarden las evidencias.

## Referencias sugeridas

- Van Rossum, G., & Drake Jr., F. L. (2024). *El tutorial de Python*. Python Software Foundation. https://docs.python.org/es/3.12/tutorial/errors.html
- Cuevas Álvarez, A. (2016). *Python 3: curso práctico* (pp. 373-385). RA-MA Editorial.
- Romano, F., Baka, B., & Phillips, D. (2019). *Getting started with Python: Understand key data structures and use Python in object-oriented programming*. Packt Publishing.
- Zambrano, J. P. (2025). *Introducción al uso de GitHub* [Objeto virtual de información]. Repositorio Institucional UNAD. https://repository.unad.edu.co/handle/10596/75876
- Silva, F. D. (2025). *Basics of using GitHub* [Objeto virtual de información]. Repositorio Institucional UNAD. https://repository.unad.edu.co/handle/10596/75882
