from funciones_examen import (
    leer_opcion,
    cupos_tipo,
    busqueda_precio,
    buscar_codigo,
    actualizar_precio,
    validar_codigo,
    validar_nombre,
    validar_tipo,
    validar_duracion,
    validar_acceso_piscina, 
    validar_incluye_clases,
    validar_horario,
    validar_precio,
    validar_cupos,
    agregar_plan,
    eliminar_plan,
    convertir_booleano,
    leer_entero,
    leer_entero_positivo,
    leer_entero_no_negativo,
    leer_sn

)
#Diccionarios: 

planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [35990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
}


# Menu principal.

while True:

    print("\n --- MENÚ PRINCIPAL ---")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("-----------------------")

    opcion = leer_opcion()

   
   # Opción 1: Cupos por tipo de plan

    if opcion == 1:

        tipo = input("Ingrese tipo de plan a consultar: ")

        cupos_tipo(tipo, planes, inscripciones)

     # Opción 2: Búsqueda de planes por rango de precio

    elif opcion == 2:

        while True:

            try:

                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break

                print("Debe ingresar un rango válido.")

            except ValueError:

                print("Debe ingresar valores enteros")

        busqueda_precio(p_min, p_max, planes, inscripciones)

   # Opción 3: Actualizar precio de plan

    elif opcion == 3:

        while True:

            codigo = input("Ingrese código del plan: ").upper()

            nuevo_precio = leer_entero_positivo("Ingrese nuevo precio: ")

            if actualizar_precio(
                codigo,
                nuevo_precio,
                inscripciones
            ):

                print("Precio actualizado")

            else:

                print("El código no existe")

            respuesta = leer_sn("¿Desea actualizar otro precio (s/n)?: ")

            if respuesta == "n":
                break
    
    # Opción 4: Agregar plan

    elif opcion == 4:

        codigo = input("Ingrese código del plan: ").upper()

        if not validar_codigo(codigo, planes):
            print("Código inválido o ya existe.")
            continue

        nombre = input("Ingrese nombre del plan: ")

        if not validar_nombre(nombre):
            print("Nombre inválido.")
            continue

        tipo = input("Ingrese tipo (mensual/trimestral/anual): ").lower()

        if not validar_tipo(tipo):
            print("Tipo de plan inválido.")
            continue

        duracion = leer_entero_positivo("Ingrese duración (meses): ")

        if not validar_duracion(duracion):
            print("Duración inválida.")
            continue

        piscina = leer_sn("¿Incluye acceso a piscina? (s/n): ")

        if not validar_acceso_piscina(piscina):
            print("Debe ingresar 's' o 'n'.")
            continue

        clases = leer_sn("¿Incluye clases grupales? (s/n): ")

        if not validar_incluye_clases(clases):
            print("Debe ingresar 's' o 'n'.")
            continue

        horario = input("Ingrese horario: ")

        if not validar_horario(horario):
            print("Horario inválido.")
            continue

        precio = leer_entero_positivo("Ingrese precio: ")

        if not validar_precio(precio):
            print("Precio inválido.")
            continue

        cupos = leer_entero_no_negativo("Ingrese cupos: ")

        if not validar_cupos(cupos):
            print("Cupos inválidos.")
            continue

        acceso_piscina = convertir_booleano(piscina)
        incluye_clases = convertir_booleano(clases)

        if agregar_plan(
                codigo,
                nombre,
                tipo,
                duracion,
                acceso_piscina,
                incluye_clases,
                horario,
                precio,
                cupos,
                planes,
                inscripciones):

            print("Plan agregado")

        else:

            print("El código ya existe")

    # Opción 5: Eliminar plan.

    elif opcion == 5:

        codigo = input("Ingrese código del plan: ").upper()

        if eliminar_plan(codigo, planes, inscripciones):

            print("Plan eliminado")

        else:

            print("El código no existe")

    # Opción 6: Salir

    elif opcion == 6:

        print("Programa finalizado.")

        break