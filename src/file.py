import json
import os

# Ruta donde se guarda el archivo de datos.
# La carpeta "data/" se crea automáticamente si no existe.
RUTA_ARCHIVO = os.path.join("data", "registros.json")


def _asegurar_carpeta():
    """Crea la carpeta 'data/' si todavía no existe."""
    os.makedirs("data", exist_ok=True)


def load_data():
    """
    Carga los registros desde el archivo JSON.

    Casos que maneja con try-except:
      - Archivo no existe  → retorna lista vacía (programa arranca limpio).
      - Archivo dañado     → muestra mensaje de advertencia, retorna lista vacía.
      - Error de lectura   → muestra el error, retorna lista vacía.

    Retorna: lista de diccionarios (los registros guardados).
    """
    # Si el archivo no existe, no es un error: simplemente no hay datos aún.
    if not os.path.exists(RUTA_ARCHIVO):
        print("[file.py] Archivo no encontrado. Se iniciará con lista vacía.")
        return []

    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as f:
            datos = json.load(f)
        print(f"[file.py] Datos cargados correctamente ({len(datos)} registro/s).")
        return datos

    except json.JSONDecodeError:
        # El archivo existe pero su contenido no es JSON válido (está dañado).
        print("[file.py] ADVERTENCIA: el archivo está dañado o tiene formato inválido.")
        print("[file.py] Se iniciará con lista vacía para no perder más datos.")
        return []

    except OSError as e:
        # Error de permisos u otro problema del sistema operativo.
        print(f"[file.py] ERROR al leer el archivo: {e}")
        return []


def save_data(data):
    """
    Guarda la lista de registros en el archivo JSON.

    Parámetro:
      data (list): lista de diccionarios a guardar.

    Casos que maneja con try-except:
      - Error de escritura / permisos → muestra el error sin detener el programa.

    indent=2 hace que el JSON sea legible cuando abres el archivo manualmente.
    ensure_ascii=False preserva tildes y ñ correctamente.
    """
    _asegurar_carpeta()

    try:
        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"[file.py] Datos guardados correctamente ({len(data)} registro/s).")

    except OSError as e:
        print(f"[file.py] ERROR al guardar el archivo: {e}")