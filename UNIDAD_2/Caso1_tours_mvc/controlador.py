class ControladorOperadora:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        v = self.vista
        v.btn_registrar_tour.clicked.connect(self.registrar_tour)
        v.btn_limpiar_tour.clicked.connect(v.limpiar_tour)
        v.btn_buscar.clicked.connect(self.buscar)
        v.btn_ver_todos.clicked.connect(self.ver_todos)
        v.btn_reservar.clicked.connect(self.reservar)
        v.btn_limpiar_reserva.clicked.connect(v.limpiar_reserva)
        v.btn_anular.clicked.connect(self.anular)
        v.btn_actualizar.clicked.connect(self.reporte)
        v.btn_salir.clicked.connect(self.salir)
        v.tabs.currentChanged.connect(self.cambio_pestana)

        self.refrescar()
        self.reporte()

    def refrescar(self):
        self.vista.mostrar_tours(self.modelo.tours)
        self.vista.mostrar_reservas(self.modelo.reservas)

    def cambio_pestana(self, indice):
        if indice == 2: 
            self.reporte()

    def registrar_tour(self):
        try:
            nombre, precio, cupos = self.vista.datos_tour()
        except ValueError:
            self.vista.error("Datos ingresados incorrectamente.")
            return
        try:
            codigo = self.modelo.registrar(nombre, precio, cupos)
        except ValueError as e:
            self.vista.error(e)
            return
        self.vista.mensaje(f"Tour con código {codigo} ingresado correctamente")
        self.refrescar()
        self.vista.limpiar_tour()

    def ver_todos(self):
        self.vista.txt_buscar.clear()
        self.vista.mostrar_tours(self.modelo.tours)
        self.vista.mensaje("Mostrando todos los tours")

    def buscar(self):
        nombre = self.vista.pedir_nombre()
        encontrados = self.modelo.buscar(nombre)
        self.vista.mostrar_tours(encontrados)
        if len(encontrados) == 0:
            self.vista.mensaje("No se encontraron tours con ese nombre")
        else:
            self.vista.mensaje(f"{len(encontrados)} tour(s) encontrado(s)")

    def reservar(self):
        try:
            codigo, cantidad = self.vista.datos_reserva()
        except ValueError:
            self.vista.error("Ingrese un número entero.")
            return
        try:
            reserva = self.modelo.reservar(codigo, cantidad)
        except ValueError as e:
            self.vista.error(e)
            return
        tour = self.modelo.buscar_por_codigo(codigo)
        self.vista.mensaje(
            f"Reserva {reserva.numero} registrada. Total: ${reserva.total:.2f}. "
            f"Quedan {tour.cupos} cupos."
        )
        self.refrescar()
        self.vista.limpiar_reserva()

    def anular(self):
        numero = self.vista.numero_reserva_seleccionada()
        if numero is None:
            self.vista.error("Seleccione una reserva de la tabla.")
            return
        try:
            reserva = self.modelo.anular(numero)
        except ValueError as e:
            self.vista.error(e)
            return
        self.vista.mensaje(
            f"Reserva {reserva.numero} anulada. Vuelven {reserva.cantidad} cupos "
            f"al tour {reserva.codigo_tour}."
        )
        self.refrescar()

    def reporte(self):
        datos = self.modelo.reporte()
        self.vista.mostrar_reporte(
            datos["tours"],
            datos["cupos"],
            datos["activas"],
            datos["anuladas"],
            datos["recaudado"],
            datos["pocos_cupos"],
        )

    def salir(self):
        self.modelo.guardar()
        self.vista.close()