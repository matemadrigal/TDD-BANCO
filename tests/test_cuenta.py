"""
Casos de prueba para la clase Cuenta
Siguiendo TDD (Test-Driven Development)
"""
import unittest
from cuenta import Cuenta


class TestCuenta(unittest.TestCase):
    """Casos de prueba para la clase Cuenta"""

    def test_1_nueva_cuenta_saldo_cero(self):
        """
        Requisito 1: Cuando se crea una nueva cuenta el saldo debe de ser cero.
        """
        cuenta = Cuenta()
        self.assertEqual(cuenta.obtener_saldo(), 0,
                        "El saldo inicial de una nueva cuenta debe ser 0")

    def test_2_ingreso_aumenta_saldo(self):
        """
        Requisito 2: Cuando hacemos un ingreso, el saldo de esa cuenta será
        el valor del saldo inicial más el dinero ingresado
        """
        cuenta = Cuenta()
        saldo_inicial = cuenta.obtener_saldo()
        monto_ingreso = 100

        cuenta.ingresar(monto_ingreso)

        saldo_esperado = saldo_inicial + monto_ingreso
        self.assertEqual(cuenta.obtener_saldo(), saldo_esperado,
                        f"Después de ingresar {monto_ingreso}, el saldo debe ser {saldo_esperado}")

    def test_2_multiples_ingresos(self):
        """
        Requisito 2: Prueba con múltiples ingresos
        """
        cuenta = Cuenta()
        cuenta.ingresar(50)
        cuenta.ingresar(30)
        cuenta.ingresar(20)

        self.assertEqual(cuenta.obtener_saldo(), 100,
                        "Después de ingresar 50, 30 y 20, el saldo debe ser 100")

    def test_3_retiro_disminuye_saldo(self):
        """
        Requisito 3: Cuando retiramos dinero, el saldo de la cuenta pasa a ser
        el valor del saldo inicial menos el dinero retirado
        """
        cuenta = Cuenta()
        cuenta.ingresar(100)  # Primero ingresamos dinero
        saldo_inicial = cuenta.obtener_saldo()
        monto_retiro = 30

        cuenta.retirar(monto_retiro)

        saldo_esperado = saldo_inicial - monto_retiro
        self.assertEqual(cuenta.obtener_saldo(), saldo_esperado,
                        f"Después de retirar {monto_retiro}, el saldo debe ser {saldo_esperado}")

    def test_3_multiples_retiros(self):
        """
        Requisito 3: Prueba con múltiples retiros
        """
        cuenta = Cuenta()
        cuenta.ingresar(100)
        cuenta.retirar(20)
        cuenta.retirar(30)

        self.assertEqual(cuenta.obtener_saldo(), 50,
                        "Después de ingresar 100 y retirar 20 y 30, el saldo debe ser 50")

    def test_4_retiro_excesivo_lanza_excepcion(self):
        """
        Requisito 4: Si intentamos retirar más dinero del que tenemos en la cuenta
        saltará una excepción.
        """
        cuenta = Cuenta()
        cuenta.ingresar(50)

        with self.assertRaises(ValueError) as context:
            cuenta.retirar(100)

        self.assertIn("fondos insuficientes", str(context.exception).lower(),
                     "La excepción debe indicar fondos insuficientes")

    def test_4_retiro_exacto_no_lanza_excepcion(self):
        """
        Requisito 4: Retirar exactamente el saldo disponible debe funcionar
        """
        cuenta = Cuenta()
        cuenta.ingresar(50)
        cuenta.retirar(50)

        self.assertEqual(cuenta.obtener_saldo(), 0,
                        "Retirar todo el saldo debe dejar la cuenta en 0")

    def test_combinacion_operaciones(self):
        """
        Prueba integradora: combinación de ingresos y retiros
        """
        cuenta = Cuenta()
        self.assertEqual(cuenta.obtener_saldo(), 0)

        cuenta.ingresar(100)
        self.assertEqual(cuenta.obtener_saldo(), 100)

        cuenta.retirar(30)
        self.assertEqual(cuenta.obtener_saldo(), 70)

        cuenta.ingresar(50)
        self.assertEqual(cuenta.obtener_saldo(), 120)

        cuenta.retirar(20)
        self.assertEqual(cuenta.obtener_saldo(), 100)


if __name__ == '__main__':
    unittest.main()
