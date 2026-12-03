import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.uic import loadUi

# Carpeta donde está este archivo .py (y el .ui, y el logo)
CARPETA = Path(__file__).resolve().parent


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi(str(CARPETA / "ventana.ui"), self)
        self.pushButton_2.clicked.connect(self.mostrarMensaje)
        self.pushButton.clicked.connect(self.limpiar)
        self.tabla.setColumnCount(8)
        self.tabla.setH

    def mostrarMensaje(self):
        qmsg = QMessageBox()
        qmsg.setWindowTitle("Mensaje")
        nombre = self.txt_nombre.text()
        apellido = self.txt_apellido.text()
        direccion = self.txt_direccion.toPlainText()
        estado_civil = self.comboBox.currentText()
        genero = "Masculino" if self.radioButton_2.isChecked() else "Femenino"
        acepta_terminos = self.checkBox.isChecked()

        qmsg.setText(f"Nombre: {nombre}\nApellido: {apellido}\nDirección: {direccion}\nEstado Civil: {estado_civil}\nGénero: {genero}\nAcepta Términos: {acepta_terminos}")
        qmsg.exec()


app = QApplication(sys.argv)
ventana_principal = VentanaPrincipal()
ventana_principal.show()
sys.exit(app.exec())