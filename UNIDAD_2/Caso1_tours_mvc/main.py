import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from modelo import Operadora
from vista import Vista
from controlador import ControladorOperadora

app = QApplication(sys.argv)

# Estilos: se cargan ANTES de crear/mostrar la ventana
ruta_qss = Path(__file__).parent / "estilos.qss"
print("Buscando QSS en:", ruta_qss, "| existe:", ruta_qss.exists())
app.setStyleSheet(ruta_qss.read_text(encoding="utf-8"))

modelo = Operadora()                                # M
vista = Vista()                                     # V
controlador = ControladorOperadora(modelo, vista)   # C

vista.show()
sys.exit(app.exec())