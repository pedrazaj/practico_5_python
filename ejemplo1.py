# Registro de alumnos usando diccionarios y listas

Datos = {
    "Alumnos": []
}

def mostrar_alumnos():
    """Muestra todos los datos de los alumnos registrados."""
    for i, alumno in enumerate(Datos["Alumnos"], start=1):
        print(f"\nAlumno {i}:")
        for clave, valor in alumno.items():
            print(f"  {clave}: {valor}")

def agregar_alumno(nombre, apellido, dni, fecha_nac, tutor, notas, faltas, amonestaciones):
    """Agrega un nuevo alumno al registro."""
    alumno = {
        "Nombre": nombre,
        "Apellido": apellido,
        "DNI": dni,
        "Fecha de nacimiento": fecha_nac,
        "Tutor": tutor,
        "Notas": notas,
        "Faltas": faltas,
        "Amonestaciones": amonestaciones,
        "Estado": "Activo"   # Nuevo campo para saber si está activo o dado de baja
    }
    Datos["Alumnos"].append(alumno)

def modificar_alumno(indice, campo, nuevo_valor):
    """Modifica un campo específico de un alumno por índice."""
    try:
        Datos["Alumnos"][indice][campo] = nuevo_valor
        print(f"Se modificó {campo} del alumno {indice+1}.")
    except IndexError:
        print("Error: No existe ese alumno.")
    except KeyError:
        print("Error: Campo inválido.")

def dar_de_baja_alumno(indice):
    """Marca a un alumno como dado de baja (expulsado)."""
    try:
        Datos["Alumnos"][indice]["Estado"] = "Baja"
        print(f"Alumno {Datos['Alumnos'][indice]['Nombre']} {Datos['Alumnos'][indice]['Apellido']} dado de baja.")
    except IndexError:
        print("Error: No existe ese alumno.")

# ------------------ Ejemplo de uso ------------------

# Agregar alumnos
agregar_alumno("Juan", "Pérez", "12345678", "2005-03-15", "Carlos Pérez", [8, 9, 7], 2, 0)
agregar_alumno("María", "Gómez", "87654321", "2006-07-20", "Ana Gómez", [10, 9, 10], 0, 1)

# Mostrar todos
mostrar_alumnos()

# Modificar datos
modificar_alumno(0, "Faltas", 3)

# Dar de baja alumno
dar_de_baja_alumno(1)

# Mostrar nuevamente
mostrar_alumnos()
