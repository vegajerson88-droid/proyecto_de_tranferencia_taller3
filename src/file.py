"""
file.py — Persistencia de datos en archivo JSON.

Responsabilidad única: leer y escribir el archivo de datos.
No contiene lógica de negocio ni validaciones.
"""

import json
import os
from typing import List

RUTA_ARCHIVO: str = os.path.join("data", "registros.json")


def _asegurar_carpeta() -> None:
    """Crea la carpeta 'data/' si no existe todavía."""
    os.makedirs("data", exist_ok=True)


def load_data() -> List[dict]:
    """
    Carga los registros desde el archivo JSON.

    Maneja tres casos de error sin detener el programa:
        - Archivo inexistente → retorna lista vacía (inicio limpio).
        - JSON dañado         → avisa y retorna lista vacía.
        - Error de sistema    → avisa y retorna lista vacía.

    Returns:
        Lista de diccionarios con los registros guardados.
    """
    if not os.path.exists(RUTA_ARCHIVO):
        print("[file] Archivo no encontrado. Iniciando con lista vacía.")
        return []

    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as f:
            datos: List[dict] = json.load(f)
        print(f"[file] {len(datos)} registro(s) cargado(s).")
        return datos

    except json.JSONDecodeError:
        print("[file] ADVERTENCIA: archivo dañado. Iniciando con lista vacía.")
        return []

    except OSError as e:
        print(f"[file] ERROR al leer el archivo: {e}")
        return []


def save_data(data: List[dict]) -> None:
    """
    Guarda la lista completa de registros en el archivo JSON.

    Sobreescribe el archivo en cada llamada (fuente de verdad única).
    ensure_ascii=False preserva tildes y ñ. indent=2 para legibilidad.

    Args:
        data: Lista de diccionarios a persistir.

    Raises:
        No lanza excepciones — los errores de escritura se muestran en consola.
    """
    _asegurar_carpeta()
    try:
        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"[file] {len(data)} registro(s) guardado(s).")

    except OSError as e:
        print(f"[file] ERROR al guardar el archivo: {e}")