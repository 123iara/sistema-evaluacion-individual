import json
import os
import unittest
from pathlib import Path
import datos_generales.persistencia as persistencia


class PruebasExcepcionesArchivos(unittest.TestCase):

    def setUp(self):
        self.estudiantes_original = persistencia.ARCHIVO_ESTUDIANTES
        self.materias_original = persistencia.ARCHIVO_MATERIAS
        self.roles_original = persistencia.ARCHIVO_ROLES

        persistencia.ARCHIVO_ESTUDIANTES = Path("tests/estudiantes_prueba.csv")
        persistencia.ARCHIVO_MATERIAS = Path("tests/materias_prueba.json")
        persistencia.ARCHIVO_ROLES = Path("tests/roles_prueba.json")

    def tearDown(self):
        if persistencia.ARCHIVO_MATERIAS.exists():
            os.remove(persistencia.ARCHIVO_MATERIAS)

        persistencia.ARCHIVO_ESTUDIANTES = self.estudiantes_original
        persistencia.ARCHIVO_MATERIAS = self.materias_original
        persistencia.ARCHIVO_ROLES = self.roles_original

    def test_cargar_datos_rechaza_json_invalido(self):
        with persistencia.ARCHIVO_MATERIAS.open("w", encoding="utf-8") as archivo:
            archivo.write("{datos incorrectos}")

        with self.assertRaises(json.JSONDecodeError):
            persistencia.cargar_datos()