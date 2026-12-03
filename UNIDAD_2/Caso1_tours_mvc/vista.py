from pathlib import Path
from PyQt6.QtWidgets import (
    QMainWindow, QTableWidgetItem, QMessageBox, QAbstractItemView, QHeaderView
)
from PyQt6.uic import loadUi

CARPETA = Path(__file__).parent

class Vista(QMainWindow):
    """Solo lee y muestra. No valida ni decide nada: eso lo hace el modelo."""

    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana_tours.ui"), self)

        for tabla in (self.tabla_tours, self.tabla_reservas):
            tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
            tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
            tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
            tabla.verticalHeader().setVisible(False)
            tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        # Anular empieza apagado y se activa al seleccionar una fila
        self.btn_anular.setEnabled(False)
        self.tabla_reservas.itemSelectionChanged.connect(self._actualizar_boton_anular)

    def _actualizar_boton_anular(self):
        self.btn_anular.setEnabled(self.tabla_reservas.currentRow() >= 0)

    # ---------- LEER (equivalente a los pedir_... de consola) ----------
    def datos_tour(self):
        nombre = self.txt_nombre.text()
        precio = float(self.txt_precio.text().replace(",", "."))
        cupos = int(self.txt_cupos.text())
        return nombre, precio, cupos

    def datos_reserva(self):
        codigo = int(self.txt_codigo_tour.text())
        cantidad = int(self.txt_cantidad.text())
        return codigo, cantidad

    def pedir_nombre(self):
        return self.txt_buscar.text().strip()

    def numero_reserva_seleccionada(self):
        fila = self.tabla_reservas.currentRow()
        if fila < 0:
            return None
        return int(self.tabla_reservas.item(fila, 0).text())

    # ---------- MOSTRAR ----------
    def mostrar_tours(self, tours):
        self.tabla_tours.setRowCount(0)
        for t in tours:
            fila = self.tabla_tours.rowCount()
            self.tabla_tours.insertRow(fila)
            valores = [t.codigo, t.nombre, f"{t.precio:.2f}", t.cupos]
            for col, valor in enumerate(valores):
                self.tabla_tours.setItem(fila, col, QTableWidgetItem(str(valor)))

    def mostrar_reservas(self, reservas):
        self.tabla_reservas.setRowCount(0)
        for r in reservas:
            fila = self.tabla_reservas.rowCount()
            self.tabla_reservas.insertRow(fila)
            valores = [r.numero, r.codigo_tour, r.cantidad,
                       f"{r.total:.2f}", r.fecha, r.estado]
            for col, valor in enumerate(valores):
                self.tabla_reservas.setItem(fila, col, QTableWidgetItem(str(valor)))

    def mostrar_reporte(self, tours, cupos, activas, anuladas, recaudado, pocos_cupos):
        self.lbl_total_tours.setText(str(tours))
        self.lbl_cupos_disp.setText(str(cupos))
        self.lbl_activas.setText(str(activas))
        self.lbl_anuladas.setText(str(anuladas))
        self.lbl_recaudado.setText(f"${recaudado:.2f}")

        self.lst_pocos_cupos.clear()
        if len(pocos_cupos) == 0:
            self.lst_pocos_cupos.addItem("No hay tours con menos de 5 cupos.")
        else:
            for t in pocos_cupos:
                self.lst_pocos_cupos.addItem(f"{t.codigo} - {t.nombre} ({t.cupos} cupos)")

    def mensaje(self, texto):
        self.lbl_estado.setText(str(texto))

    def error(self, texto):
        self.lbl_estado.setText(f"Error: {texto}")
        QMessageBox.warning(self, "Error", str(texto))

    # ---------- LIMPIAR ----------
    def limpiar_tour(self):
        self.txt_nombre.clear()
        self.txt_precio.clear()
        self.txt_cupos.clear()
        self.txt_nombre.setFocus()

    def limpiar_reserva(self):
        self.txt_codigo_tour.clear()
        self.txt_cantidad.clear()
        self.txt_codigo_tour.setFocus()