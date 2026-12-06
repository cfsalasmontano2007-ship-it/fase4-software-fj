"""Aplicación de consola para gestionar clientes, servicios y reservas."""

from clientes import Cliente
from excepciones import ErrorCliente, ErrorReserva, ErrorServicio, ErrorSistema
from registro_errores import registrar_error
from reservas import Reserva
from servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala


class SistemaGestion:
    """Coordina los módulos y mantiene datos en memoria durante la ejecución."""

    def __init__(self):
        self.clientes = {}
        self.servicios = {}
        self.reservas = {}

    @staticmethod
    def _validar_codigo(codigo, tipo):
        if not isinstance(codigo, str) or not codigo.strip():
            raise ErrorSistema(f"El código de {tipo} no puede quedar vacío.")
        return codigo.strip().upper()

    def registrar_cliente(self, identificador, nombre, correo, telefono):
        codigo = self._validar_codigo(identificador, "cliente")
        if codigo in self.clientes:
            raise ErrorCliente(f"Ya existe el cliente {codigo}.")
        cliente = Cliente(codigo, nombre, correo, telefono)
        self.clientes[codigo] = cliente
        return cliente

    def registrar_servicio(self, identificador, servicio):
        codigo = self._validar_codigo(identificador, "servicio")
        if not isinstance(servicio, (ReservaSala, AlquilerEquipo, AsesoriaEspecializada)):
            raise ErrorServicio("El objeto ingresado no es un servicio válido.")
        if codigo in self.servicios:
            raise ErrorServicio(f"Ya existe el servicio {codigo}.")
        self.servicios[codigo] = servicio
        return servicio

    def crear_reserva(self, identificador, id_cliente, id_servicio, duracion, cantidad=1):
        codigo = self._validar_codigo(identificador, "reserva")
        if codigo in self.reservas:
            raise ErrorReserva(f"Ya existe la reserva {codigo}.")
        id_cliente = self._validar_codigo(id_cliente, "cliente")
        id_servicio = self._validar_codigo(id_servicio, "servicio")
        if id_cliente not in self.clientes:
            raise ErrorReserva(f"No existe el cliente {id_cliente}.")
        if id_servicio not in self.servicios:
            raise ErrorReserva(f"No existe el servicio {id_servicio}.")
        reserva = Reserva(codigo, self.clientes[id_cliente], self.servicios[id_servicio], duracion, cantidad)
        self.reservas[codigo] = reserva
        return reserva

    def obtener_reserva(self, identificador):
        codigo = self._validar_codigo(identificador, "reserva")
        try:
            return self.reservas[codigo]
        except KeyError as error:
            raise ErrorSistema(f"No existe la reserva {codigo}.") from error

    def mostrar_clientes(self):
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes.values():
            print(cliente.mostrar_informacion(), "\n" + "-" * 40, sep="\n")

    def mostrar_servicios(self):
        if not self.servicios:
            print("No hay servicios registrados.")
            return
        for codigo, servicio in self.servicios.items():
            print(f"Código: {codigo}\n{servicio.describir_servicio()}\n" + "-" * 40)

    def mostrar_reservas(self):
        if not self.reservas:
            print("No hay reservas registradas.")
            return
        for reserva in self.reservas.values():
            print(reserva.mostrar_informacion())


def leer_texto(mensaje):
    valor = input(mensaje).strip()
    if not valor:
        raise ValueError("Este campo no puede quedar vacío.")
    return valor


def leer_numero(mensaje, entero=False):
    try:
        valor = int(input(mensaje)) if entero else float(input(mensaje))
    except ValueError as error:
        tipo = "entero" if entero else "número"
        raise ValueError(f"Ingresa un {tipo} válido.") from error
    if valor <= 0:
        raise ValueError("El valor debe ser mayor que cero.")
    return valor


def leer_cantidad():
    texto = input("Cantidad (Enter para usar 1): ").strip()
    if not texto:
        return 1
    try:
        cantidad = int(texto)
    except ValueError as error:
        raise ValueError("La cantidad debe ser un número entero.") from error
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor que cero.")
    return cantidad


def mostrar_menu():
    print("\n=== SOFTWARE FJ: GESTIÓN DE CLIENTES, SERVICIOS Y RESERVAS ===")
    print("1. Registrar cliente\n2. Mostrar clientes\n3. Registrar servicio")
    print("4. Mostrar servicios\n5. Crear reserva\n6. Mostrar reservas")
    print("7. Confirmar reserva\n8. Cancelar reserva")
    print("9. Procesar reserva confirmada\n0. Salir")


def registrar_cliente_menu(sistema):
    cliente = sistema.registrar_cliente(
        leer_texto("Identificador (ej. C001): "),
        leer_texto("Nombre completo: "),
        leer_texto("Correo electrónico: "),
        leer_texto("Teléfono: "),
    )
    print("Cliente registrado correctamente.\n" + cliente.mostrar_informacion())


def registrar_servicio_menu(sistema):
    codigo = leer_texto("Código del servicio (ej. S001): ")
    print("Tipo: 1) Reserva de sala  2) Alquiler de equipo  3) Asesoría")
    tipo = leer_texto("Elige el tipo: ")
    nombre = leer_texto("Nombre del servicio: ")
    tarifa = leer_numero("Tarifa base por hora: ")
    if tipo == "1":
        servicio = ReservaSala(nombre, tarifa, leer_numero("Capacidad de personas: ", entero=True))
    elif tipo == "2":
        servicio = AlquilerEquipo(nombre, tarifa, leer_texto("Tipo de equipo: "))
    elif tipo == "3":
        servicio = AsesoriaEspecializada(nombre, tarifa, leer_texto("Especialidad: "))
    else:
        raise ValueError("Elige 1, 2 o 3 para el tipo de servicio.")
    sistema.registrar_servicio(codigo, servicio)
    print("Servicio registrado correctamente.\n" + servicio.describir_servicio())


def crear_reserva_menu(sistema):
    codigo = leer_texto("Código de reserva (ej. R001): ")
    id_cliente = leer_texto("Código del cliente: ")
    id_servicio = leer_texto("Código del servicio: ")
    duracion = leer_numero("Duración en horas: ")
    cantidad = leer_cantidad()
    reserva = sistema.crear_reserva(codigo, id_cliente, id_servicio, duracion, cantidad)
    print(f"Reserva creada. Estado: {reserva.estado}")


def ejecutar():
    sistema = SistemaGestion()
    while True:
        mostrar_menu()
        opcion = "sin seleccionar"
        try:
            opcion = input("Selecciona una opción: ").strip()
            if opcion == "0":
                print("Gracias por usar el sistema Software FJ.")
                break
            acciones = {
                "1": lambda: registrar_cliente_menu(sistema),
                "2": sistema.mostrar_clientes,
                "3": lambda: registrar_servicio_menu(sistema),
                "4": sistema.mostrar_servicios,
                "5": lambda: crear_reserva_menu(sistema),
                "6": sistema.mostrar_reservas,
                "7": lambda: print(sistema.obtener_reserva(leer_texto("Código de la reserva a confirmar: ")).confirmar()),
                "8": lambda: print(sistema.obtener_reserva(leer_texto("Código de la reserva a cancelar: ")).cancelar()),
                "9": lambda: print(
                    "Reserva procesada. Costo: ${:,.0f}".format(
                        sistema.obtener_reserva(leer_texto("Código de la reserva a procesar: ")).procesar()
                    )
                ),
            }
            if opcion not in acciones:
                raise ValueError("Opción inválida. Elige un número del 0 al 9.")
            acciones[opcion]()
        except (ErrorSistema, ValueError, TypeError) as error:
            print(f"Error controlado en la opción {opcion}: {error}")
            registrar_error(f"Opción {opcion}: {error}")
        except KeyboardInterrupt:
            print("\nEjecución interrumpida.")
            break
        except Exception as error:
            print(f"Error inesperado en la opción {opcion}: {error}")
            registrar_error(f"Error inesperado en opción {opcion}: {error}")


if __name__ == "__main__":
    ejecutar()
