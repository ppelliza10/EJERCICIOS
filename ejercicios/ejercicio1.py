import os

ARCHIVO = "salida.txt"


def ingresar_paciente():
    print("\n--- INGRESAR PACIENTE ---")

    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    edad = input("Edad: ")

    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as archivo:
            registros = archivo.readlines()
            numero = len(registros) + 1
    else:
        numero = 1

    with open(ARCHIVO, "a") as archivo:
        archivo.write(f"{numero}|{nombre}|{apellido}|{edad}|\n")

    print("\nPaciente guardado correctamente.\n")


def ver_pacientes():
    print("\n--- LISTA DE PACIENTES ---")

    if not os.path.exists(ARCHIVO):
        print("No hay pacientes registrados.\n")
        return

    with open(ARCHIVO, "r") as archivo:
        contenido = archivo.read()

    print(contenido)


while True:
    print("========== MENÚ ==========")
    print("1. Registrar paciente")
    print("2. Ver pacientes")
    print("3. Salir")
    print("==========================")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        ingresar_paciente()

    elif opcion == "2":
        ver_pacientes()

    elif opcion == "3":
        print("\nPrograma finalizado.")
        break

    else:
        print("\nOpción inválida.\n")