while True:
    print("\n--- MENÚ ---")
    print("1. Dividir números")
    print("2. Abrir archivo")
    print("3. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        try:
            a = float(input("Dividendo: "))
            b = float(input("Divisor: "))
            print(f"Resultado: {a / b}")
        except ValueError:
            print("Error: debes ingresar números válidos.")
        except ZeroDivisionError:
            print("Error: no se puede dividir entre cero.")
        except Exception as e:
            print(f"Error inesperado: {e}")

    elif opcion == "2":
        try:
            nombre = input("Nombre del archivo: ")
            with open(nombre, "r") as f:
                print(f"Primera línea: {f.readline()}")
        except FileNotFoundError:
            print("Error: el archivo no existe.")
        except Exception as e:
            print(f"Error inesperado: {e}")

    elif opcion == "3":
        print("Saliendo...")
        break

    else:
        print("Opción no válida. Elige 1, 2 o 3.")