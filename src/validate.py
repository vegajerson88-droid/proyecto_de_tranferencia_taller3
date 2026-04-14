"""
validate.py — Funciones de validación de campos.

Responsabilidad única: verificar que los datos sean correctos.
No guarda nada, no imprime nada — solo valida y lanza ValueError si algo falla.
"""

import re


def validar_id(id_registro: int) -> bool:
    """
    Verifica que el ID sea un entero positivo.

    Args:
        id_registro: Valor a validar como ID.

    Returns:
        True si es válido.

    Raises:
        ValueError: Si el ID no es un entero positivo.
    """
    if not isinstance(id_registro, int) or id_registro <= 0:
        raise ValueError(
            f"ID inválido: '{id_registro}'. Debe ser un entero positivo."
        )
    return True


def validar_nombre(nombre: str) -> bool:
    """
    Verifica que el nombre no esté vacío y solo contenga letras y espacios.

    Args:
        nombre: Cadena de texto con el nombre a validar.

    Returns:
        True si es válido.

    Raises:
        ValueError: Si el nombre está vacío o contiene caracteres no permitidos.
    """
    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("El nombre no puede estar vacío.")
    if not re.match(r"^[A-Za-záéíóúÁÉÍÓÚñÑ\s]+$", nombre.strip()):
        raise ValueError(
            f"Nombre inválido: '{nombre}'. Solo se permiten letras y espacios."
        )
    return True


def validar_email(email: str) -> bool:
    """
    Verifica que el email tenga formato válido (algo@algo.algo).

    Args:
        email: Cadena de texto con el email a validar.

    Returns:
        True si es válido.

    Raises:
        ValueError: Si el email no tiene formato válido.
    """
    patron = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    if not isinstance(email, str) or not re.match(patron, email.strip()):
        raise ValueError(f"Email inválido: '{email}'.")
    return True


def validar_edad(edad: int) -> bool:
    """
    Verifica que la edad sea un entero entre 1 y 120.

    Args:
        edad: Valor numérico a validar como edad.

    Returns:
        True si es válido.

    Raises:
        ValueError: Si la edad está fuera del rango permitido.
    """
    if not isinstance(edad, int) or not (1 <= edad <= 120):
        raise ValueError(
            f"Edad inválida: '{edad}'. Debe ser un número entre 1 y 120."
        )
    return True


def validar_registro(id_registro: int, nombre: str, email: str, edad: int) -> bool:
    """
    Valida todos los campos de un registro en una sola llamada.

    Args:
        id_registro: ID del registro.
        nombre: Nombre completo.
        email: Correo electrónico.
        edad: Edad en años.

    Returns:
        True si todos los campos son válidos.

    Raises:
        ValueError: Si cualquier campo no supera su validación.
    """
    validar_id(id_registro)
    validar_nombre(nombre)
    validar_email(email)
    validar_edad(edad)
    return True