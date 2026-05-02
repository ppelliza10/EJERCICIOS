import os

# ---------------------------------
# Carpetas
# ---------------------------------
carpeta_entrada = "patients"
carpeta_salida = "his"
archivo_salida = "hce.txt"

if not os.path.exists(carpeta_salida):
    os.mkdir(carpeta_salida)


# Lista general
pacientes = []


# 1

ruta = os.path.join(carpeta_entrada, "archivo_python_asmt.txt")

if os.path.exists(ruta):

    with open(ruta, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            if "3O|" in linea:

                linea = linea.replace("¬", "").strip()

                datos = linea.split("|")

                id_paciente = datos[2]
                codigo = datos[3]
                
                partes_codigo = codigo.split("-")

                if len(partes_codigo) >= 4:
                    fecha_cruda = partes_codigo[3]

                    if len(fecha_cruda) == 8:
                        fecha = fecha_cruda[6:8] + "/" + fecha_cruda[4:6] + "/" + fecha_cruda[0:4]
                    else:
                        fecha = fecha_cruda
                else:
                    fecha = "No registra"

                nombre_texto = datos[4].replace("^", " ").strip()
                partes = nombre_texto.split()

                nombre = partes[0]
                apellido = partes[1]

                eps = datos[6]
                edad = datos[7]
                genero = datos[-1]

                pacientes.append([
                    id_paciente,nombre,apellido,
                    edad,genero,fecha,eps
                ])

# 2

ruta = os.path.join(carpeta_entrada, "archivo_python_asmt2.txt")

if os.path.exists(ruta):

    with open(ruta, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            if "3O|" in linea:

                linea = linea.replace("¬", "").strip()

                datos = linea.split("|")

                id_paciente = datos[2]
                codigo = datos[3]
                
                partes_codigo = codigo.split("-")

                if len(partes_codigo) >= 4:
                    fecha_cruda = partes_codigo[3]

                    if len(fecha_cruda) == 8:
                        fecha = fecha_cruda[6:8] + "/" + fecha_cruda[4:6] + "/" + fecha_cruda[0:4]
                    else:
                        fecha = fecha_cruda
                else:
                    fecha = "No registra"

                nombre_texto = datos[4].replace("^", " ").strip()
                partes = nombre_texto.split()

                nombre = partes[0]
                apellido = partes[1]

                eps = datos[6]
                edad = datos[7]
                genero = datos[-1]

                pacientes.append([
                    id_paciente,nombre,apellido,
                    edad,genero,fecha,eps
                ])

# 3

ruta = os.path.join(carpeta_entrada, "archivo_python_asmt3.txt")

if os.path.exists(ruta):

    with open(ruta, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            if linea.startswith("3O|"):

                datos = linea.split("|")

                id_paciente = datos[2]

                codigo = datos[3]
                
                partes_codigo = codigo.split("-")

                if len(partes_codigo) >= 4:
                    fecha_cruda = partes_codigo[3]

                    if len(fecha_cruda) == 8:
                        fecha = fecha_cruda[6:8] + "/" + fecha_cruda[4:6] + "/" + fecha_cruda[0:4]
                    else:
                        fecha = fecha_cruda
                else:
                    fecha = "No registra"

                nombre_texto = datos[4].replace("^", " ").strip()
                partes = nombre_texto.split()

                nombre = partes[0]
                apellido = partes[1]

                eps = datos[6]
                edad = datos[7]
                genero = datos[-1].strip()

                pacientes.append([
                    id_paciente, nombre, apellido,
                    edad, genero, fecha, eps
                ])

# 4

ruta = os.path.join(carpeta_entrada, "archivo_python_asmt4.txt")

if os.path.exists(ruta):

    with open(ruta, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            if linea.startswith("3O|"):

                datos = linea.split("|")

                id_paciente = datos[2]

                codigo = datos[3]
                
                partes_codigo = codigo.split("-")

                if len(partes_codigo) >= 4:
                    fecha_cruda = partes_codigo[3]

                    if len(fecha_cruda) == 8:
                        fecha = fecha_cruda[6:8] + "/" + fecha_cruda[4:6] + "/" + fecha_cruda[0:4]
                    else:
                        fecha = fecha_cruda
                else:
                    fecha = "No registra"

                nombre_texto = datos[4].replace("^", " ").strip()
                partes = nombre_texto.split()

                nombre = partes[0]
                apellido = partes[1]

                eps = datos[6]
                edad = datos[7]
                genero = datos[-1].strip()

                pacientes.append([
                    id_paciente, nombre, apellido,
                    edad, genero, fecha, eps
                ])

# 5

ruta = os.path.join(carpeta_entrada, "archivo_python_asmt5.txt")

if os.path.exists(ruta):

    with open(ruta, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            if linea.startswith("3O|"):

                datos = linea.split("|")

                id_paciente = datos[2]

                codigo = datos[3]
                
                partes_codigo = codigo.split("-")

                if len(partes_codigo) >= 4:
                    fecha_cruda = partes_codigo[3]

                    if len(fecha_cruda) == 8:
                        fecha = fecha_cruda[6:8] + "/" + fecha_cruda[4:6] + "/" + fecha_cruda[0:4]
                    else:
                        fecha = fecha_cruda
                else:
                    fecha = "No registra"

                nombre_texto = datos[4].replace("^", " ").strip()
                partes = nombre_texto.split()

                nombre = partes[0]
                apellido = partes[1]

                eps = datos[6]
                edad = datos[7]
                genero = datos[-1].strip()

                pacientes.append([
                    id_paciente, nombre, apellido,
                    edad, genero, fecha, eps
                ])

# otro 

ruta = os.path.join(carpeta_entrada, "DICOM_File0.txt")

if os.path.exists(ruta):

    with open(ruta, "r", encoding="utf-8") as archivo:

        for linea in archivo:

            if linea.startswith("PAD"):

                datos = linea.split("¬")

                nombre_texto = datos[5]
                partes = nombre_texto.split("^")

                apellido = partes[0]
                nombre = partes[1]

                id_paciente = datos[7]
                genero = datos[8]
                edad = datos[9]

                fecha = "No registra"
                eps = "No registra"

                pacientes.append([
                    id_paciente, nombre, apellido,
                    edad, genero, fecha, eps
                ])


ruta_final = os.path.join(carpeta_salida, archivo_salida)

with open(ruta_final, "w", encoding="utf-8") as salida:

    salida.write("|Id|Nombre|Apellido|Edad|Género|FechaNacimiento|EPS\n")

    for paciente in pacientes:

        fila = "|".join(paciente)
        salida.write("|" + fila + "\n")


print("Archivo generado correctamente")