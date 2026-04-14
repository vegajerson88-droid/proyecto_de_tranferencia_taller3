"""
service.py — Lógica de negocio CRUD completa.

Responsabilidad única: operaciones sobre los registros.
Usa validate.py para validar y file.py para persistir.
No imprime menús ni pide datos al usuario.
"""

from typing import List, Optional
from validate import validar_registro, validar_nombre, validar_email, validar_edad
from file import load_data, save_data

# ── Estado en memoria ─────────────────────────────────────────────────────────
registros: List[dict] = []
ids_usados: set = set()


def _sincronizar_desde_archivo() -> None:
    """Carga el archivo y reconstruye las estructuras en memoria."""
    global registros, ids_usados
    datos = load_data()
    registros = datos
    ids_usados = {r["id"] for r in datos}


_sincronizar_desde_archivo()


# ── CREATE ────────────────────────────────────────────────────────────────────

def new_register(id_registro: int, nombre: str, email: str, edad: int) -> dict:
    """
    Crea, valida y persiste un nuevo registro.

    Args:
        id_registro: Identificador único entero positivo.
        nombre: Nombre completo (solo letras y espacios).
        email: Correo electrónico válido.
        edad: Edad entre 1 y 120.

    Returns:
        Diccionario con los datos del registro creado.

    Raises:
        ValueError: Si el ID ya existe o algún campo no es válido.
    """
    if id_registro in ids_usados:
        raise ValueError(f"ID {id_registro} ya existe. No se permiten duplicados.")

    validar_registro(id_registro, nombre, email, edad)

    nuevo: dict = {
        "id": id_registro,
        "nombre": nombre.strip(),
        "email": email.strip().lower(),
        "edad": edad,
    }
    registros.append(nuevo)
    ids_usados.add(id_registro)
    save_data(registros)

    print(f"[service] Registro creado: ID={id_registro}, nombre='{nuevo['nombre']}'")
    return nuevo


# ── READ ──────────────────────────────────────────────────────────────────────

def list_records(ordenar_por: str = "id") -> List[dict]:
    """
    Retorna todos los registros ordenados por el campo indicado.

    Usa lambda como key de sorted() para ordenar sin modificar la lista original.

    Args:
        ordenar_por: Campo de ordenamiento — "id", "nombre" o "edad".

    Returns:
        Lista ordenada de registros. Lista vacía si no hay registros.
    """
    campos_validos = ("id", "nombre", "edad")
    if ordenar_por not in campos_validos:
        print(f"[service] Campo inválido '{ordenar_por}'. Usando 'id'.")
        ordenar_por = "id"

    if not registros:
        print("[service] No hay registros guardados.")
        return []

    # LAMBDA: extrae el valor del campo para que sorted() sepa cómo comparar
    lista_ordenada: List[dict] = sorted(registros, key=lambda r: r[ordenar_por])

    print(f"\n{'='*62}")
    print(f"  REGISTROS ({len(registros)} total)  —  ordenados por '{ordenar_por}'")
    print(f"{'='*62}")
    for r in lista_ordenada:
        print(
            f"  ID: {r['id']:>3}  |  {r['nombre']:<22}  |"
            f"  {r['email']:<26}  |  Edad: {r['edad']}"
        )
    print(f"{'='*62}\n")
    return lista_ordenada


def search_record(campo: str, valor) -> List[dict]:
    """
    Busca registros por campo y valor.

    Usa list comprehension para filtrar sin bucles explícitos.
    La búsqueda de texto es parcial e insensible a mayúsculas.

    Args:
        campo: Campo donde buscar — "id", "nombre" o "email".
        valor: Valor a buscar (int para id, str para los demás).

    Returns:
        Lista de registros que coinciden con la búsqueda.

    Raises:
        ValueError: Si el campo no es válido.
    """
    campo = campo.lower().strip()
    if campo not in ("id", "nombre", "email"):
        raise ValueError(f"Campo inválido: '{campo}'. Use: id, nombre, email.")

    # LIST COMPREHENSION: filtra en una sola línea según el tipo de campo
    if campo == "id":
        resultados: List[dict] = [r for r in registros if r["id"] == valor]
    else:
        resultados = [
            r for r in registros
            if str(valor).lower() in r[campo].lower()
        ]

    if not resultados:
        print(f"[service] Sin resultados para {campo}='{valor}'.")
    else:
        print(f"[service] {len(resultados)} resultado(s) para {campo}='{valor}':")
        for r in resultados:
            print(
                f"  -> ID={r['id']}, nombre='{r['nombre']}', "
                f"email='{r['email']}', edad={r['edad']}"
            )
    return resultados


# ── UPDATE ────────────────────────────────────────────────────────────────────

def update_record(
    id_registro: int,
    nombre: Optional[str] = None,
    email: Optional[str] = None,
    edad: Optional[int] = None,
) -> dict:
    """
    Actualiza uno o más campos de un registro existente.

    Solo modifica los campos que recibe (los None se ignoran).
    Usa list comprehension dentro de next() para localizar el registro.

    Args:
        id_registro: ID del registro a modificar.
        nombre: Nuevo nombre (opcional).
        email: Nuevo email (opcional).
        edad: Nueva edad (opcional).

    Returns:
        Diccionario con los datos actualizados del registro.

    Raises:
        ValueError: Si el ID no existe, no se pasa ningún campo,
                    o algún valor nuevo no es válido.
    """
    if not any([nombre, email, edad]):
        raise ValueError("Debes proporcionar al menos un campo para actualizar.")

    # LIST COMPREHENSION dentro de next(): busca el primero que coincida o None
    registro: Optional[dict] = next(
        (r for r in registros if r["id"] == id_registro), None
    )

    if registro is None:
        raise ValueError(f"No existe ningún registro con ID={id_registro}.")

    antes: dict = dict(registro)

    if nombre is not None:
        validar_nombre(nombre)
        registro["nombre"] = nombre.strip()

    if email is not None:
        validar_email(email)
        registro["email"] = email.strip().lower()

    if edad is not None:
        validar_edad(edad)
        registro["edad"] = edad

    save_data(registros)
    print(f"[service] ID={id_registro} actualizado.")
    print(f"  Antes  : {antes}")
    print(f"  Despues: {registro}")
    return registro


# ── DELETE ────────────────────────────────────────────────────────────────────

def delete_record(id_registro: int) -> None:
    """
    Elimina el registro con el ID indicado.

    Usa list comprehension para reconstruir la lista sin ese elemento.

    Args:
        id_registro: ID del registro a eliminar.

    Raises:
        ValueError: Si el ID no existe.
    """
    global registros, ids_usados

    if id_registro not in ids_usados:
        raise ValueError(
            f"No existe ningún registro con ID={id_registro}. Nada fue eliminado."
        )

    # LIST COMPREHENSION: nueva lista excluyendo el registro eliminado
    registros = [r for r in registros if r["id"] != id_registro]
    ids_usados.discard(id_registro)

    save_data(registros)
    print(
        f"[service] ID={id_registro} eliminado. "
        f"Registros restantes: {len(registros)}"
    )