class ControladorOperadora:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self):
        while True:
            opcion = self.vista.menu()
            if opcion == 1:
                try:
                    nombre, precio, cupos = self.vista.pedir_datos_tour()
                except ValueError:
                    self.vista.error("Datos ingresados incorrectamente.")
                    continue
                try:
                    codigo = self.modelo.registrar(nombre, precio, cupos)
                    self.vista.mensaje(f"Tour con código {codigo} ingresado correctamente")
                except ValueError as e:
                    self.vista.error(e)

            elif opcion == 2:
                self.vista.mostrar_tours(self.modelo.tours)

            elif opcion == 3:
                try:
                    codigo = self.vista.pedir_codigo()
                    if self.modelo.buscar_por_codigo(codigo) is None:
                        self.vista.error("No existe ese código.")
                        continue
                    cantidad = self.vista.pedir_cantidad()
                except ValueError:
                    self.vista.error("Ingrese un número entero.")
                    continue
                try:
                    self.vista.mensaje(self.modelo.reservar(codigo, cantidad))
                except ValueError as e:
                    self.vista.error(e)

            elif opcion == 4:
                nombre = self.vista.pedir_nombre()
                self.vista.mostrar_tours(self.modelo.buscar(nombre))

            elif opcion == 5:
                try:
                    numero = self.vista.pedir_numero()
                except ValueError:
                    self.vista.error("Ingrese un número entero.")
                    continue
                try:
                    self.vista.mensaje(self.modelo.anular(numero))
                except ValueError as e:
                    self.vista.error(e)

            elif opcion == 6:
                self.vista.mostrar_reservas(self.modelo.reservas)

            elif opcion == 7:
                datos = self.modelo.reporte()
                self.vista.mostrar_reporte(
                    datos["tours"],
                    datos["cupos"],
                    datos["activas"],
                    datos["anuladas"],
                    datos["recaudado"],
                    datos["pocos_cupos"]
    )

            elif opcion == 8:
                self.modelo.guardar()
                self.vista.mensaje("Saliendo")
                break

            else:
                self.vista.error("Opción no válida.")