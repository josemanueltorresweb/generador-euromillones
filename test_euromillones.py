import unittest
from unittest.mock import patch
import io
from contextlib import redirect_stdout
import euromillones


class GeneradorTests(unittest.TestCase):
    def test_filtros_predeterminados(self):
        validas = euromillones.filtrar((2, 3), 115, 140)
        self.assertEqual(len(validas), 60260)
        for numeros in validas:
            self.assertEqual(len(set(numeros)), 5)
            self.assertTrue(all(n in tramo for n, tramo in zip(numeros, euromillones.TRAMOS)))
            self.assertIn(euromillones.contar_pares(numeros), (2, 3))
            self.assertTrue(115 <= sum(numeros) <= 140)

    def test_suma_exacta(self):
        validas = euromillones.filtrar((3,), 126, 126)
        self.assertTrue(validas)
        self.assertTrue(all(sum(n) == 126 and euromillones.contar_pares(n) == 3 for n in validas))

    def test_suma_imposible(self):
        self.assertEqual(euromillones.filtrar((3,), 125, 125), [])

    def test_menu_y_estrellas(self):
        salida = io.StringIO()
        with patch("builtins.input", side_effect=["s"]), redirect_stdout(salida):
            euromillones.main()
        linea = next(l for l in salida.getvalue().splitlines() if l.startswith("Estrellas"))
        estrellas = list(map(int, linea.split()[1:]))
        self.assertEqual(len(set(estrellas)), 2)
        self.assertTrue(all(1 <= n <= 12 for n in estrellas))


if __name__ == "__main__":
    unittest.main()
