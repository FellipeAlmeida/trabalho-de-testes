import unittest
from sistema import calcula_desconto

class CalcDescontoTest(unittest.TestCase):

    def test_total_compras_abaixo_100(self):
        result = calcula_desconto(99)
        self.assertEqual(result, False)

    def test_total_compras_100(self):
        result = calcula_desconto(100)
        self.assertEqual(result, 10)

    def test_total_compras_acima_100(self):
        result = calcula_desconto(101)
        self.assertEqual(result, 10)

    def test_total_compras_acima_500(self):
        result = calcula_desconto(501)
        self.assertEqual(result, 20)

    def test_valores_negativos(self):
        with self.assertRaises(ValueError):
            result = calcula_desconto(-10)
