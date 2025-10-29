# TDD - Banco

Proyecto de desarrollo guiado por pruebas (TDD) para implementar una clase Cuenta bancaria.

## Descripción

Este proyecto implementa una clase `Cuenta` siguiendo la metodología TDD (Test-Driven Development). La clase permite gestionar operaciones bancarias básicas como ingresos y retiros.

## Requisitos Implementados

1. **Saldo inicial cero**: Cuando se crea una nueva cuenta el saldo debe de ser cero.
2. **Ingresos**: Cuando hacemos un ingreso, el saldo de esa cuenta será el valor del saldo inicial más el dinero ingresado.
3. **Retiros**: Cuando retiramos dinero, el saldo de la cuenta pasa a ser el valor del saldo inicial menos el dinero retirado.
4. **Validación de fondos**: Si intentamos retirar más dinero del que tenemos en la cuenta saltará una excepción.

## Estructura del Proyecto

```
TDD-BANCO/
├── cuenta.py           # Implementación de la clase Cuenta
├── test_cuenta.py      # Casos de prueba (raíz del proyecto)
├── tests/              # Carpeta de tests para unittest discover
│   ├── __init__.py
│   └── test_cuenta.py
├── venv/              # Entorno virtual
├── README.md          # Este archivo
└── requirements.txt   # Dependencias del proyecto
```

## Instalación

1. Crear entorno virtual:
```bash
python3 -m venv venv
```

2. Activar entorno virtual:
```bash
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate  # En Windows
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Ejecución de Tests

### Con pytest (recomendado):
```bash
pytest -v
```

### Con unittest:
```bash
python -m unittest discover tests
```

### Ejecutar archivo de test directamente:
```bash
python test_cuenta.py
```

## Uso de la Clase Cuenta

```python
from cuenta import Cuenta

# Crear una nueva cuenta
cuenta = Cuenta()
print(cuenta.obtener_saldo())  # Output: 0

# Realizar un ingreso
cuenta.ingresar(100)
print(cuenta.obtener_saldo())  # Output: 100

# Realizar un retiro
cuenta.retirar(30)
print(cuenta.obtener_saldo())  # Output: 70

# Intentar retirar más de lo disponible (lanza excepción)
try:
    cuenta.retirar(100)
except ValueError as e:
    print(e)  # Output: Fondos insuficientes...
```

## Resultados de Tests

Todos los tests pasan exitosamente:

```
============================= test session starts ==============================
test_cuenta.py::TestCuenta::test_1_nueva_cuenta_saldo_cero PASSED        [ 12%]
test_cuenta.py::TestCuenta::test_2_ingreso_aumenta_saldo PASSED          [ 25%]
test_cuenta.py::TestCuenta::test_2_multiples_ingresos PASSED             [ 37%]
test_cuenta.py::TestCuenta::test_3_multiples_retiros PASSED              [ 50%]
test_cuenta.py::TestCuenta::test_3_retiro_disminuye_saldo PASSED         [ 62%]
test_cuenta.py::TestCuenta::test_4_retiro_exacto_no_lanza_excepcion PASSED [ 75%]
test_cuenta.py::TestCuenta::test_4_retiro_excesivo_lanza_excepcion PASSED [ 87%]
test_cuenta.py::TestCuenta::test_combinacion_operaciones PASSED          [100%]

============================== 8 passed in 0.01s
```

## Metodología TDD

Este proyecto fue desarrollado siguiendo el ciclo TDD:

1. **Red**: Escribir los tests primero (fallan porque no hay implementación)
2. **Green**: Implementar el código mínimo necesario para que pasen los tests
3. **Refactor**: Mejorar el código manteniendo los tests en verde

## Autor

Desarrollado como ejercicio de TDD siguiendo las especificaciones del curso.
