class OperacionInvalidaError(Exception):
    """La operación solicitada no existe."""
    pass


def calcular(a: float, b: float, operacion: str) -> float:
    """
    Realiza una operación aritmética entre a y b.

    Raises:
        OperacionInvalidaError: si la operación no existe.
        ZeroDivisionError: si se intenta dividir entre cero.
        ValueError: si los inputs no son números.
    """
    ops = {
        "suma":  lambda x, y: x + y,
        "resta": lambda x, y: x - y,
        "multi": lambda x, y: x * y,
        "divi":  lambda x, y: x / y,
    }

    if operacion not in ops:
        raise OperacionInvalidaError(
            f"'{operacion}' no es válida. Usa: {list(ops.keys())}"
        )

    if operacion == "divi" and b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")

    return ops[operacion](a, b)


# --- Programa principal ---
try:
    operacion = input("Operación (suma, resta, multi, divi): ").strip()
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))

    resultado = calcular(a, b, operacion)
    print(f"Resultado: {resultado}")

except OperacionInvalidaError as e:
    print(f"Error de operación: {e}")
except ZeroDivisionError as e:
    print(f"Error matemático: {e}")
except ValueError:
    print("Error: debes ingresar números válidos.")