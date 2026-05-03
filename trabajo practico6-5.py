ARCHIVO = "alumnos.txt"

Datos = {
    "Alumnos": []
}

def cargar_datos():
    Datos["Alumnos"].clear()
    try:
        with open(ARCHIVO, "r") as f:   
            for linea in f:
                partes = linea.strip().split(";")
                if len(partes) == 9:
                    alumno = {
                        "Nombre": partes[0],
                        "Apellido": partes[1],
                        "Nacimiento": partes[2],
                        "DNI": partes[3],
                        "Tutor": partes[4],
                        "Notas": [int(n) for n in partes[5].split(",") if n],
                        "Faltas": int(partes[6]),
                        "Amonestaciones": int(partes[7]),
                        "Estado": partes[8]
                    }
                    Datos["Alumnos"].append(alumno)
    except FileNotFoundError:
        pass

def guardar_datos():
    with open(ARCHIVO, "w") as f:   
        for alumno in Datos["Alumnos"]:
            notas = ",".join(str(n) for n in alumno["Notas"])
            linea = f"{alumno['Nombre']};{alumno['Apellido']};{alumno['Nacimiento']};{alumno['DNI']};{alumno['Tutor']};{notas};{alumno['Faltas']};{alumno['Amonestaciones']};{alumno['Estado']}\n"
            f.write(linea)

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

def agregar_alumno():
    print("\n--- AGREGAR ALUMNO ---")
    nombre = input("NOMBRE : ")
    apellido = input("APELLIDO : ")
    nacimiento = input("FECHA DE NACIMIENTO (dd/mm/aaaa): ")
    dni = input("DNI: ")
    tutor = input("NOMBRE Y APELLIDO DEL TUTOR : ")

    entrada = input("NOTAS SEPARADAS POR COMAS (ej. 8,9,10): ")
    notas = []
    for n in entrada.split(","):
        if n.strip() != "":
            try:
                notas.append(int(n))
            except ValueError:
                print("ERROR: UNA DE LAS NOTAS NO ES UN NÚMERO")
                return

    faltas = pedir_entero("CANTIDAD DE FALTAS : ")
    amonestaciones = pedir_entero("CANTIDAD DE AMONESTACIONES : ")

    alumno = {
        "Nombre": nombre,
        "Apellido": apellido,
        "Nacimiento": nacimiento,
        "DNI": dni,
        "Tutor": tutor,
        "Notas": notas,
        "Faltas": faltas,
        "Amonestaciones": amonestaciones,
        "Estado": "Activo"
    }
    Datos["Alumnos"].append(alumno)
    guardar_datos()
    print("\n... ALUMNO AGREGADO CORRECTAMENTE...")

def modificar_alumno():
    mostrar_alumnos()
    if not Datos["Alumnos"]:
        return
    
    indice = pedir_entero("\nNÚMERO DE ALUMNO A MODIFICAR : ") - 1
    if indice < 0 or indice >= len(Datos["Alumnos"]):
        print("ERROR : ALUMNO INEXISTENTE.")
        return
    
    campo = input("CAMPO A MODIFICAR (Nombre, Apellido, Nacimiento, DNI, Tutor, Notas, Faltas, Amonestaciones, Estado): ")
    if campo not in Datos["Alumnos"][indice]:
        print("ERROR : CAMPO INVÁLIDO.")
        return
    
    if campo == "Notas":
        entrada = input("NUEVAS NOTAS SEPARADAS POR COMAS : ")
        notas = []
        for n in entrada.split(","):
            if n.strip() != "":
                try:
                    notas.append(int(n))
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
    
    guardar_datos()
    print("\n...DATO MODIFICADO CORRECTAMENTE...")

def dar_de_baja_alumno():
    mostrar_alumnos()
    if not Datos["Alumnos"]:
        return
    indice = pedir_entero("\nNÚMERO DE ALUMNO A DAR DE BAJA : ") - 1
    if indice < 0 or indice >= len(Datos["Alumnos"]):
        print("ERROR : ALUMNO INEXISTENTE.")
        return
    Datos["Alumnos"][indice]["Estado"] = "Expulsado"
    guardar_datos()
    print("\n...ALUMNO EXPULSADO CORRECTAMENTE...")

def menu():
    cargar_datos()
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. MOSTRAR ALUMNOS")
        print("2. AGREGAR ALUMNO")
        print("3. MODIFICAR ALUMNO")
        print("4. EXPULSAR ALUMNO")
        print("5. SALIR")

        opcion = input("SELECCIONE UNA OPCIÓN : ")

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

if __name__ == "__main__":
    menu()