from faker import Faker
from colorama import Fore
from service import new_register, registros, ids_usados

# Faker con locale "es_CO" genera nombres y datos en español colombiano
fake = Faker("es_CO")


# ══════════════════════════════════════════════════════════════════════════════
# USO DE *args / **kwargs
# ══════════════════════════════════════════════════════════════════════════════

def crear_registro_flexible(*args, **kwargs):
    """
    Función genérica de creación que acepta los campos de dos formas:

    Con *args (posicional):
        crear_registro_flexible(1, "Ana", "ana@mail.com", 25)

    Con **kwargs (por nombre, en cualquier orden):
        crear_registro_flexible(id_registro=1, nombre="Ana", email="ana@mail.com", edad=25)

    *args  → tupla con los valores posicionales recibidos
    **kwargs → diccionario con los pares clave=valor recibidos

    Esto permite llamar la función de cualquiera de las dos formas
    sin romper nada, lo que la hace más flexible y reutilizable.
    """
    # Si llegan por posición (*args), los asignamos en orden
    if args:
        if len(args) != 4:
            raise ValueError(
                f"Se esperaban 4 argumentos posicionales (id, nombre, email, edad), "
                f"pero llegaron {len(args)}."
            )
        id_registro, nombre, email, edad = args

    # Si llegan por nombre (**kwargs), los extraemos del diccionario
    elif kwargs:
        campos_requeridos = {"id_registro", "nombre", "email", "edad"}
        faltantes = campos_requeridos - kwargs.keys()
        if faltantes:
            raise ValueError(f"Faltan campos obligatorios: {faltantes}")
        id_registro = kwargs["id_registro"]
        nombre      = kwargs["nombre"]
        email       = kwargs["email"]
        edad        = kwargs["edad"]

    else:
        raise ValueError("Debes pasar los datos como argumentos posicionales o con nombre.")

    # Delega la creación real a new_register (que ya valida y persiste)
    return new_register(id_registro, nombre, email, edad)


# ══════════════════════════════════════════════════════════════════════════════
# INTEGRACIÓN CON FAKER
# ══════════════════════════════════════════════════════════════════════════════

def _generar_id_unico():
    """
    Genera un ID entero que no esté en el set de IDs ya usados.
    Empieza desde 1 y busca el primero disponible.
    """
    candidato = 1
    while candidato in ids_usados:
        candidato += 1
    return candidato


def generar_registros_falsos(cantidad=10):
    """
    Genera 'cantidad' registros con datos falsos usando Faker y los guarda.

    Usa crear_registro_flexible() con **kwargs para demostrar el uso
    de argumentos con nombre en un caso real.

    Faker genera:
        fake.name()           → nombre completo en español
        fake.unique.email()   → email único garantizado
        fake.random_int()     → entero en un rango dado
    """
    print(Fore.CYAN + f"\n  Generando {cantidad} registros falsos...\n")

    creados = 0
    errores = 0
    fake.unique.clear()  # Limpia caché de valores únicos de Faker

    for _ in range(cantidad):
        try:
            id_r   = _generar_id_unico()
            nombre = fake.name()
            email  = fake.unique.email()
            edad   = fake.random_int(min=18, max=75)

            # USO REAL DE **kwargs: pasamos los campos por nombre
            crear_registro_flexible(
                id_registro=id_r,
                nombre=nombre,
                email=email,
                edad=edad,
            )
            creados += 1

        except ValueError as e:
            # Si por alguna razón hay un conflicto, lo reportamos y seguimos
            print(Fore.RED + f"  Error en registro {id_r}: {e}")
            errores += 1

    print(Fore.GREEN  + f"\n  Registros creados exitosamente: {creados}")
    if errores:
        print(Fore.RED + f"  Registros con error:            {errores}")

    return creados