from colorama import init, Fore, Style
from service import new_register, list_records, search_record, update_record, delete_record

# init(autoreset=True) hace que el color se resetee automáticamente
# después de cada print, sin tener que escribir Style.RESET_ALL manualmente.
init(autoreset=True)


# ── Helpers de color ──────────────────────────────────────────────────────────

def ok(texto):
    """Imprime un mensaje de éxito en verde."""
    print(Fore.GREEN + texto)

def error(texto):
    """Imprime un mensaje de error en rojo."""
    print(Fore.RED + texto)

def info(texto):
    """Imprime información secundaria en cyan."""
    print(Fore.CYAN + texto)

def titulo(texto):
    """Imprime un título en amarillo."""
    print(Fore.YELLOW + Style.BRIGHT + texto)


# ── Funciones de cada opción del menú ────────────────────────────────────────

def _pedir_entero(mensaje):
    """
    Pide un entero al usuario con try-except.
    Si escribe letras u otra cosa que no sea número, muestra error y retorna None.
    """
    try:
        return int(input(Fore.WHITE + mensaje))
    except ValueError:
        error("  Error: debes ingresar un número entero.")
        return None


def _opcion_crear():
    titulo("\n  [ CREAR REGISTRO ]")
    id_r = _pedir_entero("  ID (número entero): ")
    if id_r is None:
        return

    nombre = input(Fore.WHITE + "  Nombre: ").strip()
    email  = input(Fore.WHITE + "  Email: ").strip()
    edad   = _pedir_entero("  Edad: ")
    if edad is None:
        return

    try:
        new_register(id_r, nombre, email, edad)
        ok(f"  Registro {id_r} creado correctamente.")
    except ValueError as e:
        error(f"  Error: {e}")


def _opcion_listar():
    titulo("\n  [ LISTAR REGISTROS ]")
    info("  Ordenar por: (1) ID  (2) Nombre  (3) Edad")
    opcion = _pedir_entero("  Elige una opción: ")

    campo_map = {1: "id", 2: "nombre", 3: "edad"}
    campo = campo_map.get(opcion, "id")

    if opcion not in campo_map:
        error("  Opción inválida. Se ordenará por ID.")

    list_records(ordenar_por=campo)


def _opcion_buscar():
    titulo("\n  [ BUSCAR REGISTRO ]")
    info("  Buscar por: (1) ID  (2) Nombre  (3) Email")
    opcion = _pedir_entero("  Elige una opción: ")

    if opcion == 1:
        id_r = _pedir_entero("  ID a buscar: ")
        if id_r is None:
            return
        search_record("id", id_r)

    elif opcion == 2:
        nombre = input(Fore.WHITE + "  Nombre (puede ser parcial): ").strip()
        search_record("nombre", nombre)

    elif opcion == 3:
        email = input(Fore.WHITE + "  Email (puede ser parcial): ").strip()
        search_record("email", email)

    else:
        error("  Opción inválida.")


def _opcion_editar():
    titulo("\n  [ EDITAR REGISTRO ]")
    id_r = _pedir_entero("  ID del registro a editar: ")
    if id_r is None:
        return

    info("  Deja en blanco los campos que NO quieras cambiar.")
    nombre = input(Fore.WHITE + "  Nuevo nombre (Enter para omitir): ").strip() or None
    email  = input(Fore.WHITE + "  Nuevo email  (Enter para omitir): ").strip() or None

    # La edad necesita conversión especial: puede ser None o entero
    edad_str = input(Fore.WHITE + "  Nueva edad   (Enter para omitir): ").strip()
    if edad_str:
        try:
            edad = int(edad_str)
        except ValueError:
            error("  La edad debe ser un número. Operación cancelada.")
            return
    else:
        edad = None

    try:
        update_record(id_r, nombre=nombre, email=email, edad=edad)
        ok("  Registro actualizado correctamente.")
    except ValueError as e:
        error(f"  Error: {e}")


def _opcion_eliminar():
    titulo("\n  [ ELIMINAR REGISTRO ]")
    id_r = _pedir_entero("  ID del registro a eliminar: ")
    if id_r is None:
        return

    # Confirmación antes de borrar — buena práctica en cualquier sistema
    confirmar = input(Fore.RED + f"  ¿Seguro que deseas eliminar el ID {id_r}? (s/n): ").strip().lower()
    if confirmar != "s":
        info("  Eliminación cancelada.")
        return

    try:
        delete_record(id_r)
        ok(f"  Registro {id_r} eliminado correctamente.")
    except ValueError as e:
        error(f"  Error: {e}")


# ── Menú principal ────────────────────────────────────────────────────────────

def mostrar_menu():
    """Imprime las opciones del menú con colores."""
    titulo("\n  ╔══════════════════════════════════╗")
    titulo("  ║     SISTEMA DE REGISTROS         ║")
    titulo("  ╚══════════════════════════════════╝")
    print(Fore.CYAN  + "  1." + Fore.WHITE + " Crear registro")
    print(Fore.CYAN  + "  2." + Fore.WHITE + " Listar registros")
    print(Fore.CYAN  + "  3." + Fore.WHITE + " Buscar registro")
    print(Fore.CYAN  + "  4." + Fore.WHITE + " Editar registro")
    print(Fore.CYAN  + "  5." + Fore.WHITE + " Eliminar registro")
    print(Fore.RED   + "  6." + Fore.WHITE + " Salir")
    print()


def ejecutar_menu():
    """
    Bucle principal del menú.
    Se repite indefinidamente con while True hasta que el usuario elija Salir.
    El try-except externo captura cualquier error inesperado para no romper el menú.
    """
    opciones = {
        1: _opcion_crear,
        2: _opcion_listar,
        3: _opcion_buscar,
        4: _opcion_editar,
        5: _opcion_eliminar,
    }

    while True:
        mostrar_menu()

        # try-except: si el usuario escribe letras, no se cae el programa
        try:
            opcion = int(input(Fore.YELLOW + "  Selecciona una opción: "))
        except ValueError:
            error("  Error: ingresa un número del 1 al 6.")
            continue  # Vuelve al inicio del while sin ejecutar nada más

        if opcion == 6:
            titulo("\n  Hasta luego. Datos guardados en data/registros.json")
            break  # Sale del while True

        if opcion in opciones:
            opciones[opcion]()  # Ejecuta la función correspondiente
        else:
            error("  Opción inválida. Elige entre 1 y 6.")