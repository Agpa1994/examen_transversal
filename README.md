# Examen Transversal - Gestión de Planes

Este proyecto contiene dos archivos principales:

- `funciones_examen.py`
- `main_examen.py`

## Qué hace cada archivo

### `funciones_examen.py`
Contiene las funciones que gestionan la lógica de los planes y las inscripciones:
- Lectura de opciones del menú con validación.
- Cálculo del total de cupos disponibles por tipo de plan.
- Búsqueda de planes dentro de un rango de precios.
- Búsqueda y actualización de precios de planes existentes.
- Validaciones para código, nombre, tipo, duración, acceso a piscina, clases, horario, precio y cupos.
- Agregar y eliminar planes de los diccionarios.
- Conversión de valores de entrada `s/n` a booleano.

### `main_examen.py`
Contiene el menú principal y la interacción con el usuario:
- Define datos iniciales de planes e inscripciones con diccionarios.
- Muestra un menú con opciones para:
  1. Consultar cupos por tipo de plan.
  2. Buscar planes por rango de precio.
  3. Actualizar precio de un plan.
  4. Agregar un nuevo plan.
  5. Eliminar un plan.
  6. Salir.
- Llama a las funciones de `funciones_examen.py` para procesar cada opción.
- Valida entradas del usuario antes de modificar los datos.

## Uso general

El programa se ejecuta desde `main_examen.py`. El usuario elige una opción del menú y el programa realiza operaciones sobre los diccionarios `planes` e `inscripciones`.

## Estructura de los datos

- `planes`: almacena información del plan como nombre, tipo, duración, acceso a piscina, inclusión de clases y horario.
- `inscripciones`: almacena precio y cupos disponibles para cada código de plan.
