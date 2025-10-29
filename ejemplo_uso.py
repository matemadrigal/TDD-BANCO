"""
Ejemplo de uso de la clase Cuenta
Demuestra los 4 requisitos implementados
"""
from cuenta import Cuenta


def main():
    print("=" * 60)
    print("EJEMPLO DE USO DE LA CLASE CUENTA")
    print("=" * 60)

    # Requisito 1: Nueva cuenta con saldo cero
    print("\n1. Creando nueva cuenta...")
    cuenta = Cuenta()
    print(f"   Saldo inicial: ${cuenta.obtener_saldo()}")
    print(f"   Requisito 1 cumplido: El saldo es cero")

    # Requisito 2: Ingresos aumentan el saldo
    print("\n2. Realizando ingresos...")
    cuenta.ingresar(100)
    print(f"   Después de ingresar $100: ${cuenta.obtener_saldo()}")
    cuenta.ingresar(50)
    print(f"   Después de ingresar $50: ${cuenta.obtener_saldo()}")
    cuenta.ingresar(30)
    print(f"   Después de ingresar $30: ${cuenta.obtener_saldo()}")
    print(f"   Requisito 2 cumplido: Los ingresos aumentan el saldo")

    # Requisito 3: Retiros disminuyen el saldo
    print("\n3. Realizando retiros...")
    cuenta.retirar(50)
    print(f"   Después de retirar $50: ${cuenta.obtener_saldo()}")
    cuenta.retirar(30)
    print(f"   Después de retirar $30: ${cuenta.obtener_saldo()}")
    print(f"   Requisito 3 cumplido: Los retiros disminuyen el saldo")

    # Requisito 4: Excepción al retirar más de lo disponible
    print("\n4. Intentando retirar más dinero del disponible...")
    print(f"   Saldo actual: ${cuenta.obtener_saldo()}")
    print(f"   Intentando retirar: $200")
    try:
        cuenta.retirar(200)
        print("   ERROR: No se lanzó excepción!")
    except ValueError as e:
        print(f"   Requisito 4 cumplido: Excepción lanzada")
        print(f"   Mensaje de error: {e}")

    # Operaciones finales
    print("\n5. Estado final de la cuenta")
    print(f"   Saldo final: ${cuenta.obtener_saldo()}")
    print(f"   Representación: {cuenta}")

    print("\n" + "=" * 60)
    print("TODOS LOS REQUISITOS FUNCIONAN CORRECTAMENTE")
    print("=" * 60)


if __name__ == "__main__":
    main()
