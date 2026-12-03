# pyside6-designer   inicializador

import sys
from PyQt6.QtWidgets import *

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Registro de Socios")
ventana.resize(750, 650)

contenedor = QWidget()
columna = QVBoxLayout()
fila = QHBoxLayout()
formulario = QFormLayout()
fila_genero = QHBoxLayout()

lbl_titulo = QLabel("Sistema de Registro de Socios")
columna.addWidget(lbl_titulo)

txt_Cedula = QLineEdit()
txt_Cedula.setPlaceholderText("Ingrese la cédula")
txt_Nombre = QLineEdit()
txt_Nombre.setPlaceholderText("Ingrese el nombre")
txt_Direccion = QTextEdit()
txt_telefono = QLineEdit()
txt_telefono.setPlaceholderText("Ingrese el teléfono")
txt_Direccion.setPlaceholderText("Ingrese la dirección")
txt_Direccion.setFixedHeight(150)
cbx_tipo_cuenta = QComboBox()
cbx_tipo_cuenta.addItems(["Seleccionar", "Ahorros", "Corriente", "Inversión"])
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
chbx_acepto = QCheckBox("Acepto los términos y condiciones")
boton_guardar = QPushButton("Guardar")
boton_limpiar = QPushButton("Limpiar")
boton_eliminar = QPushButton("Eliminar Socio")
boton_guardar.setFixedWidth(120)
boton_limpiar.setFixedWidth(120)

boton_eliminar.setFixedWidth(120)
tabla = QTableWidget(0, 7)
tabla.setHorizontalHeaderLabels(["Cédula", "Nombre", "Teléfono", "Dirección", "Tipo de Cuenta", "Género", "Acepto Términos"])
tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

def guardar():
    cedula = txt_Cedula.text()
    nombre = txt_Nombre.text()
    telefono = txt_telefono.text()
    direccion = txt_Direccion.toPlainText()
    tipo_cuenta = cbx_tipo_cuenta.currentText()
    genero = "Masculino" if rb_masculino.isChecked() else "Femenino" if rb_femenino.isChecked() else ""
    acepto_terminos = "Sí" if chbx_acepto.isChecked() else "No"

    if not cedula or not nombre or not telefono or not direccion or tipo_cuenta == "Seleccionar" or not genero:
        QMessageBox.warning(ventana, "Error", "Por favor complete todos los campos.")
        return

    if not validar_cedula(cedula):
        QMessageBox.warning(ventana, "Error", "La cédula no es válida.")
        return

    QMessageBox.information(ventana, "Registro Exitoso", f"Socio {nombre} registrado correctamente.")
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(cedula))
    tabla.setItem(fila, 1, QTableWidgetItem(nombre))
    tabla.setItem(fila, 2, QTableWidgetItem(telefono))
    tabla.setItem(fila, 3, QTableWidgetItem(direccion))
    tabla.setItem(fila, 4, QTableWidgetItem(tipo_cuenta))
    tabla.setItem(fila, 5, QTableWidgetItem(genero))
    tabla.setItem(fila, 6, QTableWidgetItem(acepto_terminos))
    limpiar()
boton_guardar.clicked.connect(guardar)
    
def limpiar():
    txt_Cedula.clear()
    txt_Nombre.clear()
    txt_telefono.clear()
    txt_Direccion.clear()
    cbx_tipo_cuenta.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chbx_acepto.setChecked(False)
    QMessageBox.information(ventana, "Limpieza", "Todos los campos han sido limpiados.")
boton_limpiar.clicked.connect(limpiar)
    
def validar_cedula(cedula):
    if len(cedula) != 10 or not cedula.isdigit():
        return False
    return True
    
def eliminar_fila():
    fila_seleccionada = tabla.currentRow()
    if fila_seleccionada >= 0:
        tabla.removeRow(fila_seleccionada)
        QMessageBox.information(ventana, "Eliminación", "Socio eliminado correctamente.")
    else:
        QMessageBox.warning(ventana, "Error", "Seleccione una fila para eliminar.")
boton_eliminar.clicked.connect(eliminar_fila)

formulario.addRow(QLabel("Cédula:"), txt_Cedula)
formulario.addRow(QLabel("Nombre:"), txt_Nombre)
formulario.addRow(QLabel("Teléfono:"), txt_telefono)
formulario.addRow(QLabel("Dirección:"), txt_Direccion)
formulario.addRow(QLabel("Tipo de Cuenta:"), cbx_tipo_cuenta)
fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)
formulario.addRow(QLabel("Género:"), fila_genero)
formulario.addRow(QLabel(" "), chbx_acepto)
columna.addLayout(formulario)
fila.addWidget(boton_guardar)
fila.addWidget(boton_limpiar)
fila.addWidget(boton_eliminar)
columna.addLayout(fila)
columna.addWidget(tabla)

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())