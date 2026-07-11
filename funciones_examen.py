
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))

            if 1 <= opcion <= 6:
                return opcion

            print("Debe seleccionar una opción válida")

        except ValueError:
            print("Debe seleccionar una opción válida")


# Opción 1: Cupos por tipo de plan

def cupos_tipo(tipo, planes, inscripciones):

    tipo = tipo.lower()

    total = 0

    for codigo in planes:

        if planes[codigo][1].lower() == tipo:
            total += inscripciones[codigo][1]

    print(f"El total de cupos disponibles es: {total}")


# Opción 2: Búsqueda de planes por rango de precio

def busqueda_precio(p_min, p_max, planes, inscripciones):

    lista = []

    for codigo in inscripciones:

        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]

        if precio >= p_min and precio <= p_max and cupos > 0:

            nombre = planes[codigo][0]

            lista.append(nombre + "--" + codigo)

    lista.sort()

    if len(lista) == 0:
        print("No hay planes en ese rango de precios.")

    else:
        print("Los planes encontrados son:", lista)


# Función Buscar Código.

def buscar_codigo(codigo, inscripciones):

    codigo = codigo.upper()

    for cod in inscripciones:

        if cod.upper() == codigo:
            return True

    return False


# Función Actualizar Precio.

def actualizar_precio(codigo, nuevo_precio, inscripciones):

    codigo = codigo.upper()

    if buscar_codigo(codigo, inscripciones):

        inscripciones[codigo][0] = nuevo_precio

        return True

    return False


# Funciones de Validación

def validar_codigo(codigo, planes):

    codigo = codigo.strip().upper()

    if codigo == " ":
        return False

    if codigo in planes:
        return False

    return True


def validar_nombre(nombre):

    return nombre.strip() != " "


def validar_tipo(tipo):

    tipo = tipo.lower()

    if tipo in ["mensual", "trimestral", "anual"]:
        return True

    return False


def validar_duracion(duracion):

    return duracion > 0


def validar_acceso_piscina(valor):

    return valor.lower() in ["s", "n"]


def validar_incluye_clases(valor):

    return valor.lower() in ["s", "n"]


def validar_horario(horario):

    return horario.strip() != ""


def validar_precio(precio):

    return precio > 0


def validar_cupos(cupos):

    return cupos >= 0

# Función Agregar Plan.

def agregar_plan(codigo, nombre, tipo, duracion,
                 acceso_piscina, incluye_clases,
                 horario, precio, cupos,
                 planes, inscripciones):

    codigo = codigo.upper()

    if buscar_codigo(codigo, inscripciones):
        return False

    planes[codigo] = [
        nombre,
        tipo.lower(),
        duracion,
        acceso_piscina,
        incluye_clases,
        horario
    ]

    inscripciones[codigo] = [
        precio,
        cupos
    ]

    return True


# Funcion Eliminar Plan.

def eliminar_plan(codigo, planes, inscripciones):

    codigo = codigo.upper()

    if buscar_codigo(codigo, inscripciones):

        del planes[codigo]
        del inscripciones[codigo]

        return True

    return False


# Función Convertir a Booleano.

def convertir_booleano(valor):

    if valor.lower() == "s":
        return True

    return False


# Función Leer Entero.

def leer_entero(mensaje):

    while True:

        try:

            numero = int(input(mensaje))
            return numero

        except ValueError:

            print("Debe ingresar valores enteros")


# Funcion Leer Entero Positivo.

def leer_entero_positivo(mensaje):

    while True:

        try:

            numero = int(input(mensaje))

            if numero > 0:
                return numero

            print("Debe ingresar un número mayor que cero")

        except ValueError:

            print("Debe ingresar valores enteros")


# Funcion Leer Entero No Negativo.

def leer_entero_no_negativo(mensaje):

    while True:

        try:

            numero = int(input(mensaje))

            if numero >= 0:
                return numero

            print("Debe ingresar un número mayor o igual a cero")

        except ValueError:

            print("Debe ingresar valores enteros")


# Función Leer Sí o No.

def leer_sn(mensaje):

    while True:

        valor = input(mensaje).lower().strip()

        if valor in ["s", "n"]:
            return valor

        print("Debe ingresar 's' o 'n'")
