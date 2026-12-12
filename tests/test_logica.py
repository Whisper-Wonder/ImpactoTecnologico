"""Pruebas unitarias de la lógica principal. Ejecutar: python -m unittest discover tests"""

import unittest

from digibrecha import datos, logica
from digibrecha.constantes import PREGUNTAS


def respuestas_todas(valor):
    return {pregunta[0]: valor for pregunta in PREGUNTAS}


class PruebasLogica(unittest.TestCase):
    def test_indice_minimo_y_maximo(self):
        self.assertEqual(logica.calcular_indice(respuestas_todas(0)), 0.0)
        self.assertEqual(logica.calcular_indice(respuestas_todas(4)), 100.0)

    def test_clasificacion(self):
        self.assertEqual(logica.clasificar(10), "Crítico")
        self.assertEqual(logica.clasificar(25), "Crítico")
        self.assertEqual(logica.clasificar(40), "Bajo")
        self.assertEqual(logica.clasificar(60), "Medio")
        self.assertEqual(logica.clasificar(90), "Alto")

    def test_dimension_mas_debil(self):
        self.assertEqual(logica.dimension_mas_debil({"A": 50, "B": 10, "C": 70}), "B")

    def test_buscar_por_id_y_nombre(self):
        lista = datos.datos_ejemplo()
        self.assertEqual(logica.buscar_por_id(lista, 2)["nombre"], "José Quishpe")
        self.assertIsNone(logica.buscar_por_id(lista, 999))
        self.assertEqual(len(logica.buscar_por_nombre(lista, "ana")), 1)  # solo "Ana Morocho"

    def test_estadisticas(self):
        lista = datos.datos_ejemplo()
        resumen = logica.estadisticas(lista)
        self.assertEqual(resumen["total"], len(lista))
        self.assertEqual(sum(resumen["por_nivel"].values()), len(lista))
        self.assertIsNone(logica.estadisticas([]))

    def test_ranking_ordenado(self):
        indices = [p["indice"] for p in logica.ranking(datos.datos_ejemplo())]
        self.assertEqual(indices, sorted(indices, reverse=True))


if __name__ == "__main__":
    unittest.main()
