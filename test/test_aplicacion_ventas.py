import unittest
from aplicacion_ventas.gestor_de_ventas import Gestor_de_Ventas
from aplicacion_ventas.exceptions import ImpuestoInvalidoError, DescuentoInvalidoError

class TestGestorVentas(unittest.TestCase):
    def test_calculo_preciof(self):
        gestor = Gestor_de_Ventas(100.0, 0.05, 0.10)
        self.assertEqual(gestor.calcular_precio_final(), 95.0) #ayuda a verificar si 2 valores son iguales, si no lo son, el test va a fallar
    def test_impuesto_invalido(self):
        with self.assertRaises(ImpuestoInvalidoError):
            Gestor_de_Ventas(100.0, 1.5, 0.10)
    def test_descuento_invalido(self):
        with self.assertRaises(DescuentoInvalidoError):
            Gestor_de_Ventas(100, 0.05, 1.5)
if __name__ == "__main__":
    unittest.main()

