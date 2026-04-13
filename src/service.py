from validate import validar_registro
from file import load_data, save_data

# ── Almacenamiento en memoria ────────────────────────────────────────────────
# Al importar este módulo, los datos se cargan INMEDIATAMENTE desde el archivo.
# Así cualquier registro creado en sesiones anteriores ya está disponible.
registros = []
ids_usados = set()


def _sincronizar_desde_archivo():
    """
    Carga el archivo y llena las estructuras en memoria.
    Se llama una sola vez al iniciar, y también al recargar manualmente.
    """
    global registros, ids_usados
    datos = load_data()
    registros = datos
    ids_usados = {r["id"] for r in datos}  # Reconstruye el set desde los datos cargados


# Carga automática al importar el módulo
_sincronizar_desde_archivo()


def crear_registro(id_registro, nombre, email, edad):
    """
    Crea un nuevo registro, lo valida, lo guarda en memoria Y lo persiste en disco.

    Pasos:
      1. Verificar ID duplicado (usando el set).
      2. Validar todos los campos.
      3. Agregar a la lista en memoria.
      4. Guardar TODO en el archivo JSON (save_data sobreescribe el archivo completo).
    """
    # 1. ID duplicado
    if id_registro in ids_usados:
        raise ValueError(f"Error: el ID {id_registro} ya existe. No se permiten duplicados.")

    # 2. Validaciones de campos
    validar_registro(id_registro, nombre, email, edad)

    # 3. Construir y guardar en memoria
    nuevo_registro = {
        "id": id_registro,
        "nombre": nombre.strip(),
        "email": email.strip().lower(),
        "edad": edad,
    }
    registros.append(nuevo_registro)
    ids_usados.add(id_registro)

    # 4. Persistir en disco
    save_data(registros)

    print(f"✓ Registro creado: {nuevo_registro}")
    return nuevo_registro


def listar_registros():
    """Muestra en consola todos los registros actuales (en memoria)."""
    if not registros:
        print("No hay registros guardados.")
        return []

    print(f"\n{'='*55}")
    print(f"  REGISTROS ({len(registros)} total)  —  fuente: data/registros.json")
    print(f"{'='*55}")
    for r in registros:
        print(f"  ID: {r['id']:>3}  |  {r['nombre']:<20}  |  {r['email']:<25}  |  Edad: {r['edad']}")
    print(f"{'='*55}\n")
    return registros