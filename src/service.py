from validate import validar_registro, validar_nombre, validar_email, validar_edad
from file import load_data, save_data

# ── Almacenamiento en memoria ─────────────────────────────────────────────────
registros = []
ids_usados = set()


def _sincronizar_desde_archivo():
    """Carga el archivo JSON y reconstruye las estructuras en memoria."""
    global registros, ids_usados
    datos = load_data()
    registros = datos
    ids_usados = {r["id"] for r in datos}


# Carga automática al importar el módulo
_sincronizar_desde_archivo()


# ══════════════════════════════════════════════════════════════════════════════
# C — CREATE
# ══════════════════════════════════════════════════════════════════════════════

def new_register(id_registro, nombre, email, edad):
    """
    Crea un nuevo registro, lo valida y lo persiste en disco.
    Errores: ID duplicado, campos inválidos.
    """
    if id_registro in ids_usados:
        raise ValueError(f"ID {id_registro} ya existe. No se permiten duplicados.")

    validar_registro(id_registro, nombre, email, edad)

    nuevo = {
        "id": id_registro,
        "nombre": nombre.strip(),
        "email": email.strip().lower(),
        "edad": edad,
    }
    registros.append(nuevo)
    ids_usados.add(id_registro)
    save_data(registros)

    print(f"[CREATE] Registro creado: ID={id_registro}, nombre='{nuevo['nombre']}'")
    return nuevo


# ══════════════════════════════════════════════════════════════════════════════
# R — READ
# ══════════════════════════════════════════════════════════════════════════════

def list_records(ordenar_por="id"):
    """
    Lista todos los registros ordenados por un campo.

    USO DE LAMBDA: sorted(registros, key=lambda r: r[campo])
    La lambda le dice a sorted() por qué valor comparar cada elemento.
    Ejemplo: lambda r: r["nombre"]  →  ordena alfabéticamente por nombre.
    """
    campos_validos = ("id", "nombre", "edad")
    if ordenar_por not in campos_validos:
        print(f"[LIST] Campo inválido '{ordenar_por}'. Usando 'id'.")
        ordenar_por = "id"

    if not registros:
        print("[LIST] No hay registros guardados.")
        return []

    # LAMBDA: función anónima que extrae el campo para ordenar
    lista_ordenada = sorted(registros, key=lambda r: r[ordenar_por])

    print(f"\n{'='*62}")
    print(f"  REGISTROS ({len(registros)} total)  —  ordenados por '{ordenar_por}'")
    print(f"{'='*62}")
    for r in lista_ordenada:
        print(f"  ID: {r['id']:>3}  |  {r['nombre']:<20}  |  {r['email']:<25}  |  Edad: {r['edad']}")
    print(f"{'='*62}\n")
    return lista_ordenada


def search_record(campo, valor):
    """
    Busca registros donde el campo contenga el valor dado.
    Campos válidos: "id" (búsqueda exacta), "nombre" o "email" (búsqueda parcial).

    USO DE LIST COMPREHENSION: [r for r in registros if condición]
    Filtra la lista completa en una sola línea y retorna solo los que coinciden.
    """
    campo = campo.lower().strip()
    if campo not in ("id", "nombre", "email"):
        raise ValueError(f"Campo inválido: '{campo}'. Use: id, nombre, email.")

    if campo == "id":
        # LIST COMPREHENSION — búsqueda exacta por ID (entero)
        resultados = [r for r in registros if r["id"] == valor]
    else:
        # LIST COMPREHENSION — búsqueda parcial insensible a mayúsculas
        resultados = [r for r in registros if str(valor).lower() in r[campo].lower()]

    if not resultados:
        print(f"[SEARCH] No se encontraron registros donde {campo}='{valor}'.")
    else:
        print(f"[SEARCH] {len(resultados)} resultado(s) para {campo}='{valor}':")
        for r in resultados:
            print(f"  -> ID={r['id']}, nombre='{r['nombre']}', email='{r['email']}', edad={r['edad']}")

    return resultados


# ══════════════════════════════════════════════════════════════════════════════
# U — UPDATE
# ══════════════════════════════════════════════════════════════════════════════

def update_record(id_registro, nombre=None, email=None, edad=None):
    """
    Actualiza uno o más campos de un registro existente.
    Los campos que lleguen como None se dejan igual.
    Errores: ID no existe, ningún campo proporcionado, valores inválidos.

    USO DE LIST COMPREHENSION dentro de next():
    next((r for r in registros if r["id"] == id_registro), None)
    Retorna el primer registro que coincida, o None si no existe ninguno.
    """
    if not any([nombre, email, edad]):
        raise ValueError("Debes proporcionar al menos un campo para actualizar.")

    # LIST COMPREHENSION dentro de next() — busca el registro por ID
    registro = next((r for r in registros if r["id"] == id_registro), None)

    if registro is None:
        raise ValueError(f"No existe ningún registro con ID={id_registro}.")

    antes = dict(registro)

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
    print(f"[UPDATE] ID={id_registro} actualizado.")
    print(f"  Antes  : nombre='{antes['nombre']}', email='{antes['email']}', edad={antes['edad']}")
    print(f"  Despues: nombre='{registro['nombre']}', email='{registro['email']}', edad={registro['edad']}")
    return registro


# ══════════════════════════════════════════════════════════════════════════════
# D — DELETE
# ══════════════════════════════════════════════════════════════════════════════

def delete_record(id_registro):
    """
    Elimina el registro con el ID dado.
    Errores: ID no existe.

    USO DE LIST COMPREHENSION para reconstruir la lista sin ese registro:
    [r for r in registros if r["id"] != id_registro]
    Más claro que buscar el índice y usar .pop().
    """
    global registros, ids_usados

    if id_registro not in ids_usados:
        raise ValueError(f"No existe ningún registro con ID={id_registro}. Nada fue eliminado.")

    # LIST COMPREHENSION — nueva lista excluyendo el registro borrado
    registros = [r for r in registros if r["id"] != id_registro]
    ids_usados.discard(id_registro)

    save_data(registros)
    print(f"[DELETE] Registro con ID={id_registro} eliminado. Registros restantes: {len(registros)}")