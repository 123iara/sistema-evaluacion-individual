# Crear, Leer, Actualizar y Borrar (CRUD) de alumnos
import re
from datos_generales.memoria import estudiantes, materias
from datos_generales.persistencia import (
    agregar_estudiante_csv,
    modificar_estudiante_csv,
    eliminar_estudiante_csv,
    buscar_estudiante_csv,
    obtener_siguiente_legajo_csv,
    ARCHIVO_ESTUDIANTES,
    guardar_materias
)

# Función para limpiar espacios y poner Mayúscula Inicial (lambda)
formatear_nombre = lambda texto: str(texto).strip().title()


# EXPRESIONES REGULARES PARA VALIDAR DNI Y NOMBRE:
def validar_dni(dni):
    """Verifica que el DNI tenga exactamente 8 números."""
    patron = r"^\d{8}$" 
    return bool(re.fullmatch(patron, dni))

def validar_nombre_apellido(texto):
    """Verifica que el texto contenga solo letras y espacios."""
    patron = r"^[a-zA-Z\s]+$"
    return bool(re.fullmatch(patron, texto))

# FUNCIONES CRUD:

def obtener_todos_estudiantes():
    todos = {}

    if not ARCHIVO_ESTUDIANTES.exists():
        return todos

    with open(ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
        archivo.readline()

        for linea in archivo:
            datos = linea.strip().split(",")
            dni = datos[0]

            todos[dni] = {
                "dni": dni,
                "legajo": int(datos[1]),
                "nombre": datos[2],
                "apellido": datos[3]
            }

    return todos

def crear_estudiante(dni, nombre, apellido):
    ## VALIDAMOS EL FORMATO CON REGEX
    if not validar_dni(dni):
        return False, "Error: El DNI debe ser numérico y tener 8 dígitos."
    if not validar_nombre_apellido(nombre) or not validar_nombre_apellido(apellido):
        return False, "Error: El nombre y apellido solo pueden contener letras."

    # FORMATO DEL NOMBRE Y APELLIDO
    nombre = formatear_nombre(nombre)
    apellido = formatear_nombre(apellido)

    # VERIFICAR SI EL DNI YA ESTÁ REGISTRADO
    if buscar_estudiante_csv(dni) is not None:
       return False, f"El estudiante con DNI {dni} ya está registrado."

    ## Slicing para usuario
    usuario_generado = (nombre[0:1] + apellido).lower().replace(" ", "")
    legajo = obtener_siguiente_legajo_csv()

    # Guardamos en el diccionario de memoria
    estudiante = {
        "dni": dni,
        "legajo": legajo,
        "nombre": nombre,
        "apellido": apellido,
        "usuario": usuario_generado
    }
    try:
        # Llamamos a persistencia para que actualice el CSV
        agregar_estudiante_csv(dni, estudiante)
        return True, f"Estudiante {nombre} registrado con éxito."
    except Exception as e:
        return False, f"Error al guardar los datos: {e}"


# ENCONTRAR ESTUDIANTE
def buscar_estudiante_por_dni(dni):
    estudiante = buscar_estudiante_csv(dni)

    if estudiante is not None:
        return True, estudiante

    return False, "Estudiante no encontrado."

# UPDATE Estudiante
def modificar_datos_estudiante(dni, nuevo_nombre, nuevo_apellido):
    if not validar_nombre_apellido(nuevo_nombre) or not validar_nombre_apellido(nuevo_apellido):
        return False, "Error: El nombre y apellido solo pueden contener letras."

    if buscar_estudiante_csv(dni) is None:
        return False, f"Estudiante con DNI {dni} no encontrado."

    nombre_formateado = formatear_nombre(nuevo_nombre)
    apellido_formateado = formatear_nombre(nuevo_apellido)

    try:
        encontrado = modificar_estudiante_csv(
            dni, nombre_formateado, apellido_formateado
        )

        if not encontrado:
            return False, f"Estudiante con DNI {dni} no encontrado."

        return True, f"Datos del DNI {dni} actualizados con éxito."

    except Exception as error:
        return False, f"Error al guardar los datos: {error}"
# DELETE Estudiante
def eliminar_estudiante(dni_borrar):
   

    try:
        encontrado = eliminar_estudiante_csv(dni_borrar)

        if not encontrado:
            return False, f"Estudiante con DNI {dni_borrar} no encontrado en el CSV."

        if dni_borrar in estudiantes:
            del estudiantes[dni_borrar]
        for materia in materias.values():
            materia["alumnos"] = [
                alumno for alumno in materia["alumnos"]
                if alumno["dni"] != dni_borrar
            ]

        guardar_materias()
        return True, f"Estudiante con DNI {dni_borrar} eliminado del sistema."

    except Exception as error:
        return False, f"Error al guardar los datos: {error}"

def filtrar_estudiantes_por_apellido(letra_inicial):
    if not ARCHIVO_ESTUDIANTES.exists():
        return []

    letra = letra_inicial.lower()

    with open(ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
        archivo.readline()

        lineas_filtradas = filter(
            lambda linea: linea.strip().split(",")[3][0].lower() == letra,
            archivo
        )

        nombres_completos = list(
            map(
                lambda linea: f"{linea.strip().split(',')[3]}, {linea.strip().split(',')[2]}",
                lineas_filtradas
            )
        )

    return nombres_completos