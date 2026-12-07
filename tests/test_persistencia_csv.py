import os
import unittest
from pathlib import Path
import datos_generales.persistencia as persistencia


class PruebasPersistenciaCSV(unittest.TestCase):

    def setUp(self):
        self.carpeta_original = persistencia.CARPETA_DATOS
        self.archivo_original = persistencia.ARCHIVO_ESTUDIANTES

        persistencia.CARPETA_DATOS = Path("tests")
        persistencia.ARCHIVO_ESTUDIANTES = Path("tests/estudiantes_crud_prueba.csv")

        with open(persistencia.ARCHIVO_ESTUDIANTES, "w", encoding="utf-8") as archivo:
            archivo.write("dni,legajo,nombre,apellido\n")
            archivo.write("11111111,1,Ana,Prueba\n")
            archivo.write("22222222,2,Beto,Prueba\n")

    def tearDown(self):
        archivo_auxiliar = persistencia.CARPETA_DATOS / "estudiantes_temp.csv"

        if persistencia.ARCHIVO_ESTUDIANTES.exists():
            os.remove(persistencia.ARCHIVO_ESTUDIANTES)

        if archivo_auxiliar.exists():
            os.remove(archivo_auxiliar)

        persistencia.CARPETA_DATOS = self.carpeta_original
        persistencia.ARCHIVO_ESTUDIANTES = self.archivo_original

    def test_buscar_estudiante_csv(self):
        estudiante = persistencia.buscar_estudiante_csv("11111111")
        self.assertEqual(estudiante["nombre"], "Ana")

    def test_siguiente_legajo_csv(self):
        legajo = persistencia.obtener_siguiente_legajo_csv()
        self.assertEqual(legajo, 3)

    def test_agregar_estudiante_csv(self):
        estudiante = {"legajo": 3, "nombre": "Caro", "apellido": "Prueba"}
        persistencia.agregar_estudiante_csv("33333333", estudiante)

        with open(persistencia.ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

        self.assertIn("33333333,3,Caro,Prueba", contenido)

    def test_modificar_estudiante_csv(self):
        encontrado = persistencia.modificar_estudiante_csv(
            "11111111", "Ana", "Nueva"
        )

        with open(persistencia.ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

        self.assertTrue(encontrado)
        self.assertIn("11111111,1,Ana,Nueva", contenido)
        self.assertIn("22222222,2,Beto,Prueba", contenido)

    def test_eliminar_estudiante_csv(self):
        encontrado = persistencia.eliminar_estudiante_csv("11111111")

        with open(persistencia.ARCHIVO_ESTUDIANTES, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

        self.assertTrue(encontrado)
        self.assertNotIn("11111111", contenido)
        self.assertIn("22222222,2,Beto,Prueba", contenido)