def calcular_promedio(cadena):
    """
    Lee enteros separados por comas desde una cadena,
    calcula el promedio y maneja errores de conversión.
    """
    numeros = []
    partes = cadena.split(",")

    for parte in partes:
        parte = parte.strip()
        try:
            numero = int(parte)
            numeros.append(numero)
        except ValueError:
            print(f"Advertencia: '{parte}' no es un entero válido, se omite.")

    if len(numeros) == 0:
        print("Error: no se encontraron enteros válidos.")
        return None

    promedio = sum(numeros) / len(numeros)
    return promedio


# --- Programa principal ---
entrada = input("Ingresa enteros separados por comas: ")
resultado = calcular_promedio(entrada)

if resultado is not None:
    print(f"Promedio: {resultado:.2f}")