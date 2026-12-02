# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(822, 600)

contenedor = QWidget()
columna = QVBoxLayout()
fila=QHBoxLayout()
formulario=QFormLayout()    
fila_genero=QHBoxLayout()
# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)
lbl_titulo = QLabel("Sistema de Registro de Personas")
columna.addWidget(lbl_titulo) 
 
txt_nombre=QLineEdit()
txt_apellido=QLineEdit()
txt_cedula=QLineEdit()
txt_celular=QLineEdit()
txt_direccion=QTextEdit()
txt_direccion.setPlaceholderText("Ingrese su dirección")
txt_direccion.setFixedHeight(100)
cbx_estado_civil=QComboBox()
cbx_estado_civil.addItems(["Seleccionar", "Soltero", "Casado", "Divorciado", "Viudo"])
btn_guardar=QPushButton("Guardar")
btn_limpiar=QPushButton("Limpiar")
rb_masculino=QRadioButton("Masculino")
rb_femenino=QRadioButton("Femenino")
chbx_acepto=QCheckBox("Acepto los términos y condiciones")

tabla=QTableWidget(0,8)
tabla.setHorizontalHeaderLabels(["Nombre", "Apellido", "Cédula", "Celular", "Dirección", "Estado Civil", "Género"," Acepto Términos"])

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_celular.clear()
    txt_direccion.clear()
    cbx_estado_civil.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chbx_acepto.setChecked(False)
    QMessageBox.warning(ventana, "Limpieza", "Todos los campos han sido limpiados.")
btn_limpiar.clicked.connect(limpiar)

def guardar():
    nombre = txt_nombre.text()
    apellido = txt_apellido.text()
    cedula = txt_cedula.text()
    celular = txt_celular.text()
    direccion = txt_direccion.toPlainText()
    estado_civil = cbx_estado_civil.currentText()
    genero = "Masculino" if rb_masculino.isChecked() else "Femenino" if rb_femenino.isChecked() else ""
    acepto = "Sí" if chbx_acepto.isChecked() else "No"
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(cedula))
    tabla.setItem(fila, 3, QTableWidgetItem(celular))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
    tabla.setItem(fila, 6, QTableWidgetItem(genero))
    tabla.setItem(fila, 7, QTableWidgetItem(acepto))
    QMessageBox.information(ventana, "Éxito", "Datos guardados correctamente.")
btn_guardar.clicked.connect(guardar)

formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Apellido:"), txt_apellido)
formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Celular:"), txt_celular)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Estado Civil:"), cbx_estado_civil)
formulario.addRow(QLabel("Género:"), fila_genero)
formulario.addRow(QLabel(" "), chbx_acepto)
columna.addLayout(formulario)
fila.addWidget(btn_guardar)
fila.addWidget(btn_limpiar)

fila_genero.addWidget(rb_masculino)
fila_genero.addWidget(rb_femenino)
columna.addLayout(fila)
columna.addWidget(tabla)
# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
