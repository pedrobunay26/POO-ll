from modelo import*
from vistaOperadora import Vista
from controladorOperadora import*

modelo = Operadora()
vista = Vista()
controlador = ControladorOperadora(modelo,vista)

controlador.ejecutar()