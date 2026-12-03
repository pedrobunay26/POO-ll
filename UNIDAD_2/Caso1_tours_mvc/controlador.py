class ControladorOperadora:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        v = self.vista
        # señal -> slot (las funciones van sin paréntesis)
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

        # al iniciar: mostrar lo que hay guardado
        self.refrescar()
        self.reporte()

    # ---------- utilidades ----------
    def refrescar(self):
        self.vista.mostrar_tours(self.modelo.tours)
        self.vista.mostrar_reservas(self.modelo.reservas)

    def cambio_pestana(self, indice):
        if indice == 2:  # pestaña Reporte
            self.reporte()

    # ---------- opción 1: registrar tour ----------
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

    # ---------- opciones 2 y 4: mostrar y buscar ----------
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

    # ---------- opción 3: reservar cupos ----------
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

    # ---------- opción 5: anular reserva ----------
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

    # ---------- opción 7: reporte ----------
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

    # ---------- opción 8: salir ----------
    def salir(self):
        self.modelo.guardar()
        self.vista.close()