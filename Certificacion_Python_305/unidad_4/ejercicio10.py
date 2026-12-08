import unittest
"""Convertir grados ceñsius a fharenhei"""
def celsiusi_a_fharenheit(celsius):
    return celsius* 9 / 5 + 32
class PruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celsiusi_a_fharenheit(0),32)

    def test_temperatura_decimal(self):
        self.assertAlmostEqual(celsiusi_a_fharenheit(37.2),98.96)