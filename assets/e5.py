def tiene_longitud_minima(password: str) -> bool:
    return len(password) >= 8


def tiene_al_menos_un_digito(password: str) -> bool:
    return any(caracter.isdigit() for caracter in password)


def tiene_al_menos_una_mayuscula(password: str) -> bool:
    return any(caracter.isupper() for caracter in password)


def no_tiene_espacios(password: str) -> bool:
    return " " not in password


def is_valid_password(password: str) -> bool:
    """
    Valida una contraseña según las reglas:
      1. Longitud mínima 8.
      2. Al menos un dígito.
      3. Al menos una mayúscula.
      4. Sin espacios.
    """
    if not tiene_longitud_minima(password):
        return False
    if not tiene_al_menos_un_digito(password):
        return False
    if not tiene_al_menos_una_mayuscula(password):
        return False
    if not no_tiene_espacios(password):
        return False
    return True


# --- 6 pruebas sugeridas ---
def run_tests():
    casos = [
        ("Abcdefg1",  True,  "válida: cumple todas las reglas"),
        ("abcdefg1",  False, "sin mayúscula"),
        ("ABCDEFGH",  False, "sin dígito"),
        ("Ab1",       False, "menos de 8 caracteres"),
        ("Ab cde1f",  False, "tiene espacio"),
        ("Abcdef12",  True,  "válida: 2 dígitos, 1 mayúscula"),
    ]
    for password, esperado, descripcion in casos:
        resultado = is_valid_password(password)
        estado = "PASS" if resultado == esperado else "FAIL"
        print(f"[{estado}] '{password}' → {resultado} ({descripcion})")

run_tests()