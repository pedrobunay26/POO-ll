class Vista:
    
    def menu(self):
        print("""\n
    ------------ TOURS CUENCA COLONIAL ------------
    1. Registrar tour          5. Anular reserva
    2. Mostrar tours           6. Mostrar reservas
    3. Reservar cupos          7. Reporte general
    4. Buscar por nombre       8. Salir   
              """)
        return int(input("Elija una opción: "))
    
    def pedir_datos_tour(self):
            nombre = input("Nombre: ")
            precio = float(input("Precio: "))
            cupos = int(input("Cupos: "))
            return nombre, precio, cupos
        
    def pedir_codigo(self):
        return int(input("Código: "))

    def pedir_cantidad(self):
        return int(input("Cantidad: "))

    def pedir_numero(self):
        return int(input("Número de reserva: "))

    def pedir_nombre(self):
        return input("Nombre a buscar: ")

    def mostrar_tours(self, tours):
        print(f"{'Código':<8}{'Nombre':<20}{'Precio':>8}{'Cupos':>8}")
        for t in tours:
            print(t)

    def mostrar_reservas(self, reservas):
        print(f"{'Número':<8}{'Tour':<6}{'Cant.':>6}{'Total':>10}  {'Fecha':<12}Estado")
        for r in reservas:
            print(r)

    def mostrar_reporte(self, tours_registrados, cupos_disponibles, activas, anuladas, recaudado, pocos_cupos):
        print(f"Tours registrados: {tours_registrados}")
        print(f"Cupos disponibles: {cupos_disponibles}")
        print(f"Reservas activas: {activas}")
        print(f"Reservas anuladas: {anuladas}")
        print(f"Total recaudado: ${recaudado:.2f}")
        print("Tours con menos de 5 cupos:")
        if len(pocos_cupos) == 0:
            print("No hay tours con menos de 5 cupos.")
        else:
            self.mostrar_tours(pocos_cupos)

    def mensaje(self, texto):
        print(texto)

    def error(self, texto):
        print(f"Error: {texto}")