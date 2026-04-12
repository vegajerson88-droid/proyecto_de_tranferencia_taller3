import re


def validar_id(id_registro):
    """El ID debe ser un entero positivo."""
    if not isinstance(id_registro, int) or id_registro <= 0:
        raise ValueError(f"ID inválido: '{id_registro}'. Debe ser un entero positivo.")
    return True


def validar_nombre(nombre):
    """El nombre no puede estar vacío y solo letras/espacios."""
    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("El nombre no puede estar vacío.")
    if not re.match(r"^[A-Za-záéíóúÁÉÍÓÚñÑ\s]+$", nombre.strip()):
        raise ValueError(f"Nombre inválido: '{nombre}'. Solo se permiten letras y espacios.")
    return True


def validar_email(email):
    """El email debe tener formato válido (algo@algo.algo)."""
    patron = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
    if not isinstance(email, str) or not re.match(patron, email.strip()):
        raise ValueError(f"Email inválido: '{email}'.")
    return True


def validar_edad(edad):
    """La edad debe ser un entero entre 1 y 120."""
    if not isinstance(edad, int) or not (1 <= edad <= 120):
        raise ValueError(f"Edad inválida: '{edad}'. Debe ser un número entre 1 y 120.")
    return True


def validar_registro(id_registro, nombre, email, edad):
    """Valida todos los campos de un registro a la vez."""
    validar_id(id_registro)
    validar_nombre(nombre)
    validar_email(email)
    validar_edad(edad)
    return True