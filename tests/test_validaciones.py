import unittest
from modulos_ import alumnos_CRUD

from modulos_.validaciones import validar_dni, validar_nombre, normalizar_nombre
from modulos_.alumnos_CRUD import crear_estudiante
from datos_generales.memoria import estudiantes


class PruebasValidacionesYAlumnos(unittest.TestCase):
    def tearDown(self):
        estudiantes.clear()

    def test_patrones_de_dni_y_nombre(self):
        self.assertTrue(validar_dni("12345678"))
        self.assertFalse(validar_dni("12A"))
        self.assertTrue(validar_nombre("Ana María"))
        self.assertFalse(validar_nombre("Ana123"))

    def test_normalizar_nombre_recorta_y_usa_titulo(self):
        self.assertEqual(normalizar_nombre("  ANA   MARIA "), "Ana Maria")

    def test_alta_rechaza_dni_invalido(self):
        creado, mensaje = crear_estudiante("12A", "ana", "perez")
        self.assertFalse(creado)
        self.assertIn("DNI", mensaje)
        self.assertNotIn("12A", estudiantes)
class PruebasEliminacionEstudiante(unittest.TestCase):

    def setUp(self):
        self.estudiantes_originales = alumnos_CRUD.estudiantes
        self.materias_originales = alumnos_CRUD.materias
        self.eliminar_csv_original = alumnos_CRUD.eliminar_estudiante_csv
        self.guardar_materias_original = alumnos_CRUD.guardar_materias

        alumnos_CRUD.estudiantes = {
            "11111111": {"dni": "11111111"}
        }
        alumnos_CRUD.materias = {
            "Matematica": {
                "alumnos": [
                    {"dni": "11111111"},
                    {"dni": "22222222"}
                ]
            }
        }
        alumnos_CRUD.eliminar_estudiante_csv = lambda dni: True
        alumnos_CRUD.guardar_materias = lambda: None

    def tearDown(self):
        alumnos_CRUD.estudiantes = self.estudiantes_originales
        alumnos_CRUD.materias = self.materias_originales
        alumnos_CRUD.eliminar_estudiante_csv = self.eliminar_csv_original
        alumnos_CRUD.guardar_materias = self.guardar_materias_original

    def test_eliminar_tambien_quita_alumno_de_materia(self):
        eliminado, mensaje = alumnos_CRUD.eliminar_estudiante("11111111")

        self.assertTrue(eliminado)
        self.assertNotIn("11111111", alumnos_CRUD.estudiantes)
        self.assertEqual(
            alumnos_CRUD.materias["Matematica"]["alumnos"],
            [{"dni": "22222222"}]
        )

if __name__ == "__main__":
    unittest.main()
