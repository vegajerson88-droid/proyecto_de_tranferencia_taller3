nombre_archivo = input("Ingresa el nombre del archivo: ")

archivo = None

try:
    archivo = open(nombre_archivo, "r")

except FileNotFoundError:
    print(f"Error: el archivo '{nombre_archivo}' no existe.")

except PermissionError:
    print(f"Error: no tienes permiso para abrir '{nombre_archivo}'.")

except Exception as e:
    print(f"Error inesperado: {e}")

else:
    # Solo se ejecuta si NO hubo ningún error en try
    total_lineas = len(archivo.readlines())
    print(f"El archivo tiene {total_lineas} línea(s).")

finally:
    # Siempre se ejecuta, haya error o no
    if archivo:
        archivo.close()
        print("Archivo cerrado correctamente.")
    print("Operación finalizada.")