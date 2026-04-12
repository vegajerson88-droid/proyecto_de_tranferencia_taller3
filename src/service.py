from validate import validar_registro

# Almacenamiento en memoria
registros = []         # Lista de diccionarios (los registros)
ids_usados = set()     # Set para garantizar IDs únicos


def crear_registro(id_registro, nombre, email, edad):
    """
    Crea un nuevo registro y lo guarda en memoria.
    - Valida todos los campos.
    - Verifica que el ID no esté duplicado (usando el set).
    """
    # 1. Verificar ID duplicado ANTES de validar el resto
    if id_registro in ids_usados:
        raise ValueError(f"Error: el ID {id_registro} ya existe. No se permiten duplicados.")

    # 2. Validar todos los campos
    validar_registro(id_registro, nombre, email, edad)

    # 3. Construir el diccionario del registro
    nuevo_registro = {
        "id": id_registro,
        "nombre": nombre.strip(),
        "email": email.strip().lower(),
        "edad": edad,
    }

    # 4. Guardar en la lista y registrar el ID en el set
    registros.append(nuevo_registro)
    ids_usados.add(id_registro)

    print(f"✓ Registro creado exitosamente: {nuevo_registro}")
    return nuevo_registro


def listar_registros():
    """Muestra todos los registros almacenados en memoria."""
    if not registros:
        print("No hay registros guardados.")
        return []

    print(f"\n{'='*50}")
    print(f"  REGISTROS EN MEMORIA ({len(registros)} total)")
    print(f"{'='*50}")
    for r in registros:
        print(f"  ID: {r['id']} | Nombre: {r['nombre']} | Email: {r['email']} | Edad: {r['edad']}")
    print(f"{'='*50}\n")
    return registros