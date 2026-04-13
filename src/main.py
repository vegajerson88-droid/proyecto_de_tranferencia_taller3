from service import new_register, list_records, search_record, update_record, delete_record


def separador(titulo):
    print(f"\n{'─'*55}")
    print(f"  {titulo}")
    print(f"{'─'*55}")


def main():
    print("=" * 55)
    print("  MÓDULO 3 — CRUD completo con persistencia")
    print("=" * 55)

    # ── C: CREATE ─────────────────────────────────────────────
    separador("C — Crear registros")
    try:
        new_register(1, "Ana García",    "ana@gmail.com",     25)
        new_register(2, "Luis Martínez", "luis@hotmail.com",  30)
        new_register(3, "Sofía Torres",  "sofia@yahoo.com",   22)
        new_register(4, "Carlos Ruiz",   "carlos@gmail.com",  35)
        new_register(5, "María López",   "maria@outlook.com", 28)
    except ValueError as e:
        print(f"  (Registros ya existían de sesión anterior: {e})")

    # ── R: LIST ordenado por nombre ───────────────────────────
    separador("R — Listar ordenado por nombre (lambda)")
    list_records(ordenar_por="nombre")

    # ── R: LIST ordenado por edad ─────────────────────────────
    separador("R — Listar ordenado por edad (lambda)")
    list_records(ordenar_por="edad")

    # ── R: SEARCH por nombre ──────────────────────────────────
    separador("R — Buscar por nombre (list comprehension)")
    search_record("nombre", "García")

    # ── R: SEARCH por email parcial ───────────────────────────
    separador("R — Buscar por email (list comprehension)")
    search_record("email", "gmail")

    # ── R: SEARCH por ID ──────────────────────────────────────
    separador("R — Buscar por ID exacto")
    search_record("id", 3)

    # ── R: SEARCH sin resultados ──────────────────────────────
    separador("R — Buscar algo que no existe")
    search_record("nombre", "Pepito")

    # ── U: UPDATE un campo ────────────────────────────────────
    separador("U — Actualizar solo el email del ID=2")
    try:
        update_record(2, email="luis.nuevo@gmail.com")
    except ValueError as e:
        print(f"✗ Error: {e}")

    # ── U: UPDATE varios campos ───────────────────────────────
    separador("U — Actualizar nombre y edad del ID=4")
    try:
        update_record(4, nombre="Carlos Alberto Ruiz", edad=36)
    except ValueError as e:
        print(f"✗ Error: {e}")

    # ── U: UPDATE ID que no existe ────────────────────────────
    separador("U — Intentar actualizar ID inexistente")
    try:
        update_record(99, nombre="Nadie")
    except ValueError as e:
        print(f"✗ Error esperado: {e}")

    # ── D: DELETE ─────────────────────────────────────────────
    separador("D — Eliminar el registro con ID=5")
    try:
        delete_record(5)
    except ValueError as e:
        print(f"✗ Error: {e}")

    # ── D: DELETE ID que no existe ────────────────────────────
    separador("D — Intentar eliminar ID inexistente")
    try:
        delete_record(99)
    except ValueError as e:
        print(f"✗ Error esperado: {e}")

    # ── Estado final ──────────────────────────────────────────
    separador("Estado final en memoria y en disco")
    list_records()


if __name__ == "__main__":
    main()