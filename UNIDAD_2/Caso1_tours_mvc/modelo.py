from datetime import date
from pathlib import Path

CARPETA = Path(__file__).parent
ARCHIVO_TOURS = CARPETA / "tours.txt"
ARCHIVO_RESERVAS = CARPETA / "reservas.txt"


class Tour:
    def __init__(self, codigo, nombre, precio, cupos):
        if not nombre.strip():
            raise ValueError("El nombre es obligatorio")
        if "," in nombre:
            raise ValueError("El nombre no puede tener comas")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero")
        if cupos < 0:
            raise ValueError("Los cupos no pueden ser negativos")
        self.codigo = codigo
        self.nombre = nombre.strip()
        self.precio = precio
        self.cupos = cupos

    def __str__(self):
        return f"{self.codigo:<8}{self.nombre:<20}{self.precio:>8.2f}{self.cupos:>8}"


class Reserva:
    def __init__(self, numero, codigo_tour, cantidad, total, fecha, estado):
        self.numero = numero
        self.codigo_tour = codigo_tour
        self.cantidad = cantidad
        self.total = total
        self.fecha = fecha
        self.estado = estado

    def __str__(self):
        return f"{self.numero:<8}{self.codigo_tour:<6}{self.cantidad:>6}{self.total:>10.2f}  {self.fecha:<12}{self.estado}"


class Operadora:
    def __init__(self):
        self.tours = []
        self.reservas = []
        self.cargar()

    def registrar(self, nombre, precio, cupos):
        codigo = len(self.tours) + 1
        tour = Tour(codigo, nombre, precio, cupos)
        self.tours.append(tour)
        self.guardar()
        return codigo

    def buscar_por_codigo(self, codigo):
        for t in self.tours:
            if t.codigo == codigo:
                return t
        return None

    def buscar(self, nombre):
        encontrados = []
        for t in self.tours:
            if nombre.lower() in t.nombre.lower():
                encontrados.append(t)
        return encontrados

    def reservar(self, codigo, cantidad):
        tour = self.buscar_por_codigo(codigo)
        if tour is None:
            raise ValueError("No existe ese código")
        if cantidad <= 0:
            raise ValueError("La cantidad solicitada debe ser mayor a cero")
        if cantidad > 10:
            raise ValueError("Máximo 10 cupos por reserva")
        if cantidad > tour.cupos:
            raise ValueError(f"Solo hay {tour.cupos} cupos disponibles")

        total = tour.precio * cantidad
        tour.cupos -= cantidad
        numero = len(self.reservas) + 1
        fecha = str(date.today())
        reserva = Reserva(numero, tour.codigo, cantidad, total, fecha, "Activa")
        self.reservas.append(reserva)
        self.guardar()
        return reserva

    def buscar_por_numero(self, numero):
        for r in self.reservas:
            if r.numero == numero:
                return r
        raise ValueError("La reserva no existe")

    def anular(self, numero):
        reserva = self.buscar_por_numero(numero)
        if reserva.estado != "Activa":
            raise ValueError(f"La reserva {numero} ya está anulada")
        reserva.estado = "Anulada"
        tour = self.buscar_por_codigo(reserva.codigo_tour)
        tour.cupos += reserva.cantidad
        self.guardar()
        return reserva

    def reporte(self):
        tours_registrados = len(self.tours)

        cupos_disponibles = 0
        for t in self.tours:
            cupos_disponibles += t.cupos

        activas = 0
        anuladas = 0
        recaudado = 0
        for r in self.reservas:
            if r.estado == "Activa":
                activas += 1
                recaudado += r.total
            else:
                anuladas += 1

        pocos_cupos = []
        for t in self.tours:
            if t.cupos < 5:
                pocos_cupos.append(t)

        return {
            "tours": tours_registrados,
            "cupos": cupos_disponibles,
            "activas": activas,
            "anuladas": anuladas,
            "recaudado": recaudado,
            "pocos_cupos": pocos_cupos,
        }

    def guardar(self):
        with open(ARCHIVO_TOURS, "w", encoding="utf-8") as archivo:
            for t in self.tours:
                archivo.write(f"{t.codigo},{t.nombre},{t.precio},{t.cupos}\n")

        with open(ARCHIVO_RESERVAS, "w", encoding="utf-8") as archivo:
            for r in self.reservas:
                archivo.write(
                    f"{r.numero},{r.codigo_tour},{r.cantidad},{r.total},{r.fecha},{r.estado}\n"
                )

    def cargar(self):
        try:
            with open(ARCHIVO_TOURS, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    linea = linea.strip()
                    if linea:
                        datos = linea.split(",")
                        self.tours.append(
                            Tour(int(datos[0]), datos[1], float(datos[2]), int(datos[3]))
                        )
        except FileNotFoundError:
            self.registrar("Centro histórico", 15.00, 20)
            self.registrar("El Cajas", 35.00, 12)
            self.registrar("Ingapirca", 45.00, 16)
            self.guardar()

        try:
            with open(ARCHIVO_RESERVAS, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    linea = linea.strip()
                    if linea:
                        datos = linea.split(",")
                        self.reservas.append(
                            Reserva(int(datos[0]), int(datos[1]), int(datos[2]),
                                    float(datos[3]), datos[4], datos[5])
                        )
        except FileNotFoundError:
            pass