
Datos = {
    "Alumnos": []
}


def mostrar_alumnos():
    if not Datos["Alumnos"]:
        print("\n... NO HAY ALUMNOS REGISTRADOS ...")
    else:
        for i, alumno in enumerate(Datos["Alumnos"]):
            print(f"\nALUMNO {i+1}:")
            for clave, valor in alumno.items():
                print(f"  {clave}: {valor}")

def pedir_entero(mensaje):
     
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("ERROR: DEBE INGRESAR UN NÚMERO ENTERO.")

def pedir_lista_enteros(mensaje):
    """Solicita una lista de enteros separados por comas."""
    while True:
        entrada = input(mensaje)
        try:
            # Convertimos cada parte directamente a entero
            return [int(n) for n in entrada.split(",") if n != ""]
        except ValueError:
            print("ERROR : DEBE INGRESAR SOLO NÚMEROS SEPARADOS POR COMAS.")
                  
def agregar_alumno():
    print("\n--- AGREGAR ALUMNO ---")
    nombre = input("NOMBRE : ")
    apellido = input("APELLIDO : ")
    dni = input("DNI: ")
    tutor = input("NOMBRE Y APELLIDO DEL TUTOR : ")

    # Ingreso y validación de notas
    entrada = input("NOTAS SEPARADAS POR COMAS (ej. 8,9,10): ")
    partes = entrada.split(",")
    notas = []
    for n in partes:
        if n != "":
            try:
                numero = int(n)
                notas.append(numero)
            except ValueError:
                print("ERROR: UNA DE LAS NOTAS NO ES UN NÚMERO")
                return

    faltas = pedir_entero("CANTIDAD DE FALTAS : ")
    amonestaciones = pedir_entero("CANTIDAD DE AMONESTACIONES : ")

    alumno = {
        "Nombre": nombre,
        "Apellido": apellido,
        "DNI": dni,
        "Tutor": tutor,
        "Notas": notas,   # <-- aquí se guardan las notas
        "Faltas": faltas,
        "Amonestaciones": amonestaciones,
        "Estado": "Activo"
    }
    Datos["Alumnos"].append(alumno)
    print("\n... ALUMNO AGREGADO CORRECTAMENTE...")

def modificar_alumno():
    mostrar_alumnos()
    if not Datos["Alumnos"]:
        return
    
    indice = pedir_entero("\nNÚMERO DE ALUMNO A MODIFICAR : ") - 1
    if indice < 0 or indice >= len(Datos["Alumnos"]):
        print("ERROR : ALUMNO INEXISTENTE.")
        return
    
    campo = input("CAMPO A MODIFICAR (Nombre, Apellido, DNI, Tutor, Notas, Faltas, Amonestaciones, Estado): ")
    if campo not in Datos["Alumnos"][indice]:
        print("ERROR : CAMPO INVÁLIDO.")
        return
    
    if campo == "Notas":  
        entrada = input("NUEVAS NOTAS SEPARADAS POR COMAS : ")
        partes = entrada.split(",")
        notas = []
        for n in partes:
            if n != "":
                try:
                    numero = int(n)
                    notas.append(numero)
                except ValueError:
                    print("ERROR: UNA DE LAS NOTAS NO ES UN NÚMERO")
                    return
        Datos["Alumnos"][indice][campo] = notas
    elif campo in ["Faltas", "Amonestaciones"]:
        try:
            Datos["Alumnos"][indice][campo] = int(input(f"NUEVO VALOR PARA {campo}: "))
        except ValueError:
            print("ERROR: DEBE INGRESAR UN NÚMERO ENTERO.")
            return
    else:
        nuevo_valor = input(f"NUEVO VALOR PARA {campo}: ")    
        Datos["Alumnos"][indice][campo] = nuevo_valor
    
    print("\n...DATO MODIFICADO CORRECTAMENTE...")

    nuevo_valor = input("NUEVO VALOR : ")
    if campo in ["Faltas", "Amonestaciones"]:
        try:
            nuevo_valor = int(nuevo_valor)
        except ValueError:
            print("ERROR : DEBE INGRESAR UN NÚMERO ENTERO.")
            return
    Datos["Alumnos"][indice][campo] = nuevo_valor
    print("\n...DATO MODIFICADO CORRECTAMENTE...")

def dar_de_baja_alumno():
    mostrar_alumnos()
    if not Datos["Alumnos"]:
        return
    indice = pedir_entero("\nNÚMERO DE ALUMNO A DAR DE BAJA : ") - 1
    if indice < 0 or indice >= len(Datos["Alumnos"]):
        print("ERROR : ALUMNO INEXISTENTE.")
        return
    Datos["Alumnos"][indice]["Estado"] = "Baja"
    print("\n...ALUMNO DADO DE BAJA CORRECTAMENTE...")


def menu():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. MOSTRAR ALUMNO")
        print("2. AGREGAR ALUMNO")
        print("3. MODIFICAR ALUMNO")
        print("4. DAR DE BAJA ALUMNO")
        print("5. SALIR")

        opcion = input("SELECCIONES UNA OPCIÓN : ")

        if opcion == "1":
            mostrar_alumnos()
        elif opcion == "2":
            agregar_alumno()
        elif opcion == "3":
            modificar_alumno()
        elif opcion == "4":
            dar_de_baja_alumno()
        elif opcion == "5":
            print("\n...SALIENDO DEL PROGRAMA...")
            break
        else:
            print("\n...OPCIÓN INVÁLIDA...")

# ------------------ Ejecución ------------------
menu()
