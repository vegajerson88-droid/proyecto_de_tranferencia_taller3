from service import crear_registro, listar_registros


def main():
    print("=" * 55)
    print("  MÓDULO 2 — Persistencia en archivos JSON")
    print("=" * 55)

    # ── Al arrancar, service.py ya cargó los datos del archivo ──────────────
    print("\n[0] Estado inicial (datos cargados desde archivo):")
    listar_registros()

    # ── Crear registros nuevos ───────────────────────────────────────────────
    print("\n[1] Creando registros nuevos...")
    try:
        crear_registro(1, "Ana García",    "ana@gmail.com",    25)
        crear_registro(2, "Luis Martínez", "luis@hotmail.com", 30)
        crear_registro(3, "Sofía Torres",  "sofia@yahoo.com",  22)
    except ValueError as e:
        print(f"  (Ya existían de una sesión anterior: {e})")

    # ── Listar todo ──────────────────────────────────────────────────────────
    print("\n[2] Listando todos los registros:")
    listar_registros()

    # ── Probar ID duplicado ──────────────────────────────────────────────────
    print("\n[3] Intentando ID duplicado (ID=1)...")
    try:
        crear_registro(1, "Otro Nombre", "otro@mail.com", 40)
    except ValueError as e:
        print(f"✗ Error esperado: {e}")

    # ── Probar archivo dañado ────────────────────────────────────────────────
    print("\n[4] Simulando archivo dañado...")
    import os
    from file import RUTA_ARCHIVO, load_data, save_data
    from service import registros
    os.makedirs("data", exist_ok=True)
    with open(RUTA_ARCHIVO, "w") as f:
        f.write("esto no es json valido {{{{")

    resultado = load_data()
    print(f"  load_data() con archivo dañado retornó: {resultado} (lista vacía, programa no se cayó)")

    save_data(registros)
    print("  Archivo restaurado correctamente.")

    # ── Estado final ─────────────────────────────────────────────────────────
    print("\n[5] Estado final (lo que quedó guardado en disco):")
    listar_registros()
    print("\n  Cierra el programa y vuélvelo a correr — los datos seguirán ahí.")


if __name__ == "__main__":
    main()