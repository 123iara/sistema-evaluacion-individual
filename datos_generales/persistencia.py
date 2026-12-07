"""Lectura y escritura de los datos del sistema en CSV y JSON."""
import json
import os
from pathlib import Path

from datos_generales.memoria import ROLES, materias

CARPETA_DATOS = Path(__file__).resolve().parent.parent / "datos"
ARCHIVO_ESTUDIANTES = CARPETA_DATOS / "estudiantes.csv"
ARCHIVO_MATERIAS = CARPETA_DATOS / "materias.json"
ARCHIVO_ROLES = CARPETA_DATOS / "roles.json"

def agregar_estudiante_csv(dni, estudiante):
    CARPETA_DATOS.mkdir(exist_ok=True)

    if not ARCHIVO_ESTUDIANTES.exists():
        with open(ARCHIVO_ESTUDIANTES, "w", encoding="utf-8") as archivo:
            archivo.write("dni,legajo,nombre,apellido\n")

    with open(ARCHIVO_ESTUDIANTES, "a", encoding="utf-8") as archivo:
        archivo.write(
            f"{dni},{estudiante['legajo']},{estudiante['nombre']},{estudiante['apellido']}\n"
        )
def modificar_estudiante_csv(dni, nuevo_nombre, nuevo_apellido):
    CARPETA_DATOS.mkdir(exist_ok=True)
    archivo_auxiliar = CARPETA_DATOS / "estudiantes_temp.csv"
    encontrado = False

    with open(ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as original:
        with open(archivo_auxiliar, "w", encoding="utf-8") as auxiliar:
            encabezado = original.readline()
            auxiliar.write(encabezado)

            for linea in original:
                datos = linea.strip().split(",")

                if datos[0] == dni:
                    auxiliar.write(
                        f"{dni},{datos[1]},{nuevo_nombre},{nuevo_apellido}\n"
                    )
                    encontrado = True
                else:
                    auxiliar.write(linea)

    if encontrado:
        os.remove(ARCHIVO_ESTUDIANTES)
        os.rename(archivo_auxiliar, ARCHIVO_ESTUDIANTES)
    else:
        os.remove(archivo_auxiliar)

    return encontrado

def eliminar_estudiante_csv(dni):
    CARPETA_DATOS.mkdir(exist_ok=True)
    archivo_auxiliar = CARPETA_DATOS / "estudiantes_temp.csv"
    encontrado = False

    with open(ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as original:
        with open(archivo_auxiliar, "w", encoding="utf-8") as auxiliar:
            encabezado = original.readline()
            auxiliar.write(encabezado)

            for linea in original:
                datos = linea.strip().split(",")

                if datos[0] == dni:
                    encontrado = True
                else:
                    auxiliar.write(linea)

    if encontrado:
        os.remove(ARCHIVO_ESTUDIANTES)
        os.rename(archivo_auxiliar, ARCHIVO_ESTUDIANTES)
    else:
        os.remove(archivo_auxiliar)

    return encontrado

def buscar_estudiante_csv(dni):
    if not ARCHIVO_ESTUDIANTES.exists():
        return None

    with open(ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
        archivo.readline()

        for linea in archivo:
            datos = linea.strip().split(",")

            if datos[0] == dni:
                return {
                    "dni": datos[0],
                    "legajo": int(datos[1]),
                    "nombre": datos[2],
                    "apellido": datos[3]
                }

    return None
def obtener_siguiente_legajo_csv():
    if not ARCHIVO_ESTUDIANTES.exists():
        return 1

    legajo_mayor = 0

    with open(ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
        archivo.readline()

        for linea in archivo:
            datos = linea.strip().split(",")
            legajo = int(datos[1])

            if legajo > legajo_mayor:
                legajo_mayor = legajo

    return legajo_mayor + 1

def guardar_materias():
    """Guarda estudiantes en CSV y cursadas/notas y roles en JSON."""
    try:
        CARPETA_DATOS.mkdir(exist_ok=True)

        with ARCHIVO_ESTUDIANTES.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["dni", "legajo", "nombre", "apellido"])
            for dni, estudiante in estudiantes.items():
                escritor.writerow([
                    dni, estudiante["legajo"], estudiante["nombre"], estudiante["apellido"]
                ])

        with ARCHIVO_MATERIAS.open("w", encoding="utf-8") as archivo:
            json.dump(materias, archivo, ensure_ascii=False, indent=2)

        with ARCHIVO_ROLES.open("w", encoding="utf-8") as archivo:
            json.dump(ROLES, archivo, ensure_ascii=False, indent=2)

    except PermissionError:
        print("Error: No tiene permisos para guardar los archivos.")
        raise

    except OSError as error:
        print("Error al guardar los archivos:", error)
        raise

    except (TypeError, ValueError) as error:
        print("Error: Los datos no tienen un formato válido:", error)
        raise
    
def guardar_materias():
    """Guarda las materias y sus notas en el archivo JSON."""
    try:
        CARPETA_DATOS.mkdir(exist_ok=True)
        for materia in materias.values():
            alumnos_actualizados = []

            for alumno in materia["alumnos"]:
                if buscar_estudiante_csv(alumno["dni"]) is not None:
                    alumno_actualizado = {
                        "dni": alumno["dni"],
                        "notas": alumno["notas"]
                    }
                    alumnos_actualizados.append(alumno_actualizado)

            materia["alumnos"] = alumnos_actualizados
        with ARCHIVO_MATERIAS.open("w", encoding="utf-8") as archivo:
            json.dump(materias, archivo, ensure_ascii=False, indent=2)

    except PermissionError:
        print("Error: No tiene permisos para guardar las materias.")
        raise

    except OSError as error:
        print("Error al guardar las materias:", error)
        raise

    except (TypeError, ValueError) as error:
        print("Error: Los datos de materias no tienen un formato válido:", error)
        raise


def cargar_datos():
    """Restaura los archivos disponibles."""
    try:
        if ARCHIVO_MATERIAS.exists():
            with ARCHIVO_MATERIAS.open("r", encoding="utf-8") as archivo:
                materias.update(json.load(archivo))

        if ARCHIVO_ROLES.exists():
            with ARCHIVO_ROLES.open("r", encoding="utf-8") as archivo:
                ROLES.update(json.load(archivo))

    except FileNotFoundError:
        print("Error: No se encontró uno de los archivos de datos.")
        raise

    except PermissionError:
        print("Error: No tiene permisos para leer los archivos.")
        raise

    except json.JSONDecodeError:
        print("Error: Uno de los archivos JSON tiene un formato incorrecto.")
        raise

    except (ValueError, KeyError, TypeError) as error:
        print("Error: Los datos del archivo son incorrectos:", error)
        raise

    except OSError as error:
        print("Error al leer los archivos:", error)
        raise


