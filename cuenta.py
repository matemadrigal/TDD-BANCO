"""
Clase Cuenta - Sistema Bancario
Implementación siguiendo TDD (Test-Driven Development)
"""


class Cuenta:
    """
    Clase que representa una cuenta bancaria.

    Requisitos implementados:
    1. Cuando se crea una nueva cuenta el saldo debe de ser cero.
    2. Cuando hacemos un ingreso, el saldo de esa cuenta será el valor del
       saldo inicial más el dinero ingresado.
    3. Cuando retiramos dinero, el saldo de la cuenta pasa a ser el valor
       del saldo inicial menos el dinero retirado.
    4. Si intentamos retirar más dinero del que tenemos en la cuenta
       saltará una excepción.
    """

    def __init__(self):
        """
        Inicializa una nueva cuenta con saldo cero.

        Requisito 1: El saldo inicial debe ser cero.
        """
        self._saldo = 0

    def obtener_saldo(self):
        """
        Retorna el saldo actual de la cuenta.

        Returns:
            float: El saldo actual de la cuenta.
        """
        return self._saldo

    def ingresar(self, monto):
        """
        Realiza un ingreso en la cuenta.

        Requisito 2: El saldo será el valor del saldo inicial más el dinero ingresado.

        Args:
            monto (float): La cantidad de dinero a ingresar.

        Raises:
            ValueError: Si el monto es negativo o cero.
        """
        if monto <= 0:
            raise ValueError("El monto a ingresar debe ser mayor a cero")

        self._saldo += monto

    def retirar(self, monto):
        """
        Realiza un retiro de la cuenta.

        Requisito 3: El saldo será el valor del saldo inicial menos el dinero retirado.
        Requisito 4: Si intentamos retirar más dinero del que tenemos,
                     saltará una excepción.

        Args:
            monto (float): La cantidad de dinero a retirar.

        Raises:
            ValueError: Si el monto es negativo o cero.
            ValueError: Si el monto a retirar es mayor al saldo disponible
                       (fondos insuficientes).
        """
        if monto <= 0:
            raise ValueError("El monto a retirar debe ser mayor a cero")

        if monto > self._saldo:
            raise ValueError(
                f"Fondos insuficientes. Saldo disponible: {self._saldo}, "
                f"monto solicitado: {monto}"
            )

        self._saldo -= monto

    def __str__(self):
        """
        Representación en string de la cuenta.

        Returns:
            str: Representación de la cuenta con su saldo.
        """
        return f"Cuenta(saldo={self._saldo})"

    def __repr__(self):
        """
        Representación técnica de la cuenta.

        Returns:
            str: Representación técnica de la cuenta.
        """
        return f"Cuenta(saldo={self._saldo})"
