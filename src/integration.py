"""
integration.py — Integración con Faker y demostración de *args/**kwargs.

Responsabilidad única: generación de datos falsos y función flexible de creación.
"""

from typing import Any
from faker import Faker
from colorama import Fore
from service import new_register, ids_usados

fake = Faker("es_CO")


def crear_registro_flexible(*args: Any, **kwargs: Any) -> dict:
    """
    Función genérica de creación que acepta argumentos posicionales o con nombre.

    *args   → recibe los valores en orden: (id, nombre, email, edad)
    **kwargs → recibe los valores por nombre: id_registro=1, nombre="Ana", ...

    Esto hace la función más flexible: puede ser llamada de ambas formas
    sin necesidad de dos funciones distintas.

    Ejemplos:
        crear_registro_flexible(1, "Ana", "ana@mail.com", 25)
        crear_registro_flexible(id_registro=1, nombre="Ana", email="ana@mail.com", edad=25)

    Returns:
        Diccionario con el registro creado.

    Raises:
        ValueError: Si los argumentos son insuficientes o inválidos.
    """
    if args:
        if len(args) != 4:
            raise ValueError(
                f"Se esperaban 4 argumentos posicionales (id, nombre, email, edad), "
                f"pero llegaron {len(args)}."
            )
        id_registro, nombre, email, edad = args

    elif kwargs:
        campos_requeridos = {"id_registro", "nombre", "email", "edad"}
        faltantes = campos_requeridos - kwargs.keys()
        if faltantes:
            raise ValueError(f"Faltan campos obligatorios: {faltantes}")
        id_registro = kwargs["id_registro"]
        nombre      = kwargs["nombre"]
        email       = kwargs["email"]
        edad        = kwargs["edad"]

    else:
        raise ValueError("Debes pasar datos como argumentos posicionales o con nombre.")

    return new_register(id_registro, nombre, email, edad)


def _generar_id_unico() -> int:
    """Retorna el entero positivo más pequeño que no esté en ids_usados."""
    candidato = 1
    while candidato in ids_usados:
        candidato += 1
    return candidato


def generar_registros_falsos(cantidad: int = 10) -> int:
    """
    Genera registros con datos falsos usando Faker y los persiste.

    Usa **kwargs al llamar crear_registro_flexible() para demostrar
    el paso de argumentos con nombre en un caso de uso real.

    Args:
        cantidad: Número de registros a generar (por defecto 10).

    Returns:
        Número de registros creados exitosamente.
    """
    print(Fore.CYAN + f"\n  Generando {cantidad} registros falsos...\n")

    creados = 0
    fake.unique.clear()

    for _ in range(cantidad):
        id_r = _generar_id_unico()
        try:
            crear_registro_flexible(
                id_registro=id_r,
                nombre=fake.name(),
                email=fake.unique.email(),
                edad=fake.random_int(min=18, max=75),
            )
            creados += 1
        except ValueError as e:
            print(Fore.RED + f"  Error en ID {id_r}: {e}")

    print(Fore.GREEN + f"\n  Registros creados: {creados}")
    return creados