from service import crear_registro, listar_registros


def main():
    print("=" * 50)
    print("  MÓDULO 1 — Estructura de datos y validaciones")
    print("=" * 50)

    # ── Caso 1: Registros válidos ──────────────────────
    print("\n[1] Creando registros válidos...")
    crear_registro(1, "Ana García",    "ana@gmail.com",    25)
    crear_registro(2, "Luis Martínez", "luis@hotmail.com", 30)
    crear_registro(3, "Sofía Torres",  "sofia@yahoo.com",  22)

    # ── Caso 2: Listar todos ───────────────────────────
    print("\n[2] Listando todos los registros:")
    listar_registros()

    # ── Caso 3: ID duplicado (debe fallar) ─────────────
    print("\n[3] Intentando crear un registro con ID duplicado (ID=1)...")
    try:
        crear_registro(1, "Pedro Otro", "pedro@mail.com", 40)
    except ValueError as e:
        print(f"✗ Error esperado: {e}")

    # ── Caso 4: Nombre inválido ────────────────────────
    print("\n[4] Intentando crear un registro con nombre inválido...")
    try:
        crear_registro(4, "123 Nombre", "valid@mail.com", 28)
    except ValueError as e:
        print(f"✗ Error esperado: {e}")

    # ── Caso 5: Email inválido ─────────────────────────
    print("\n[5] Intentando crear con email inválido...")
    try:
        crear_registro(5, "Carlos López", "correo-sin-arroba", 35)
    except ValueError as e:
        print(f"✗ Error esperado: {e}")

    # ── Caso 6: Edad fuera de rango ────────────────────
    print("\n[6] Intentando crear con edad inválida...")
    try:
        crear_registro(6, "María Ruiz", "maria@mail.com", 200)
    except ValueError as e:
        print(f"✗ Error esperado: {e}")

    # ── Estado final ───────────────────────────────────
    print("\n[7] Estado final — solo deben aparecer los 3 registros válidos:")
    listar_registros()


if __name__ == "__main__":
    main()