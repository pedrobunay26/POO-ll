# POO II · Guía Práctica 2 · Patrón MVC con Qt Designer
 
**Pareja N.º 1 · Caso 01: Tours Cuenca Colonial**
 
TEC Azuay · POO II · Período 2026-2P
 
## Integrantes
 
| Nombre | Usuario de GitHub |
|---|---|
| Kevin Chicaiza | @kchicaiza |
| Pedro Buñay | @pedrobunay26 |
 
## Contenido del repositorio
 
```
.
├── README.md
├── capturas/              Capturas de las pruebas
└── caso_01/               Caso 01: Tours Cuenca Colonial
    ├── main.py
    ├── modelo.py          Modelo
    ├── vista.py           Vista
    ├── controlador.py     Controlador
    ├── ventana_tours.ui   Ventana de Qt Designer
    ├── estilos.qss        Estilos
    ├── logo.png
    ├── tours.txt          Datos de los tours
    └── reservas.txt       Datos de las reservas
```
 
## Cómo ejecutar
 
Requisitos: Python 3.12 o 3.13 y PyQt6.
 
```
pip install PyQt6
cd caso_01
python main.py
```
 
El programa guarda `tours.txt` y `reservas.txt` en la misma carpeta del código. Los datos se guardan después de cada registro, reserva o anulación, y también al pulsar **SALIR**. Al abrir el programa se vuelven a leer.
 
Si `tours.txt` no existe, se crean 3 tours iniciales. En ese caso también se reinicia `reservas.txt`.
 
## Caso 01: Tours Cuenca Colonial
 
Sistema para registrar tours y las reservas de cupos, separado en Modelo, Vista y Controlador.
 
| Capa | Archivo | Responsabilidad |
|---|---|---|
| Modelo | `modelo.py` (clases `Tour`, `Reserva` y `Operadora`) | Datos, reglas (`ValueError`), búsqueda, reporte y archivos `.txt` |
| Vista | `vista.py` y `ventana_tours.ui` | Ventana de Qt Designer: lee lo escrito y muestra resultados |
| Controlador | `controlador.py` (clase `ControladorOperadora`) | Conecta los botones con el modelo y le dice a la vista qué mostrar |
 
**Reglas que valida el modelo:** nombre obligatorio y sin comas, precio mayor que 0, cupos no negativos, código de tour existente, cantidad entre 1 y 10 por reserva, cupos suficientes, y anular solo reservas activas (los cupos vuelven al tour).
 
## Opciones de la guía en la ventana
 
| Opción | Dónde está |
|---|---|
| 1. Registrar tour | Pestaña **Tours**, botón «Registrar tour» |
| 2. Mostrar tours | Pestaña **Tours**, tabla de tours (botón «Ver todos») |
| 3. Reservar cupos | Pestaña **Reservas**, botón «Reservar» |
| 4. Buscar por nombre | Pestaña **Tours**, campo «Buscar por nombre» y botón «Buscar» |
| 5. Anular reserva | Pestaña **Reservas**, seleccionar una fila y pulsar «Anular» |
| 6. Mostrar reservas | Pestaña **Reservas**, tabla de reservas |
| 7. Reporte general | Pestaña **Reporte** |
| 8. Salir (guarda los archivos) | Botón «Salir» |
 
## Pruebas
 
### Registrar y buscar tours
 
| Prueba | Resultado esperado | Captura |
|---|---|---|
| Llenar el formulario: Turi, precio 30, 10 cupos | Datos listos para registrar sobre los 3 tours iniciales (Centro histórico, El Cajas, Ingapirca) | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/registar.png" width="400"> |
| Registrar tours nuevos (Turi y Gualaceo) | Reciben los códigos 4 y 5; mensaje «Tour con código 5 ingresado correctamente» | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/registar_2.png" width="400"> |
| Buscar «Turi» | Se muestra solo el tour 4 | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/buscar.png" width="400"> |
| Buscar «cajas» en minúsculas | Se encuentra «El Cajas» | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/buscar_2.png" width="400"> |
| Pulsar «Ver todos» | Se muestran los 5 tours | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/buscar_todos.png" width="400"> |
 
### Reservar y anular
 
| Prueba | Resultado esperado | Captura |
|---|---|---|
| Reserva: código 1, cantidad 3 | Reserva 1 registrada. Total: $45.00. Quedan 17 cupos | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/reservas.png" width="400"> |
| Tres reservas: tours 1, 2 y 5 | La última muestra: Reserva 3 registrada. Total: $20.00. Quedan 14 cupos | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/reservas_2.png" width="400"> |
| Anular la reserva 4 | Reserva 4 anulada. Vuelven 2 cupos al tour 3 | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/anular.png" width="400"> |
 
### Reporte
 
| Prueba | Resultado esperado | Captura |
|---|---|---|
| Reporte con 3 reservas activas y 2 anuladas | 5 tours, 65 cupos, $205.00 recaudados y ningún tour con menos de 5 cupos | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/reporte.png" width="400"> |
| Reporte después de más reservas | 40 cupos, 8 activas, 2 anuladas, $770.00; tours 1, 2 y 4 con menos de 5 cupos | <img src="UNIDAD_2/Caso1_tours_mvc/Capturas/reporte_2.png" width="400"> |
 
### Validaciones
 
| Prueba | Resultado esperado |
|---|---|
| Registrar un tour con el nombre vacío | Error: El nombre es obligatorio |
| Reservar con el código 9 | Error: No existe ese código |
| Reservar 11 cupos | Error: Máximo 10 cupos por reserva |
| Reservar 0 cupos | Error: La cantidad solicitada debe ser mayor a cero |
| Anular otra vez una reserva anulada | Error: La reserva N ya está anulada |
 
## Qué hizo cada integrante
 
| Integrante | Aporte |
|---|---|
| Kevin Chicaiza | Realizo la parte de la interfaz grafica, la vista y el modelo |
| Pedro Buñay | Realizo la parte del controlador, los estilos y las pruebas |
 
