# Problema 023: Ecuacion de primer grado
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    a = float(input("a: "))
    b = float(input("b: "))

    # Proceso
    if a != 0.0:
        x = -b / a
    else:
        x = 0.0

    # Salida
    print()
    print(f"x: {x}")


if __name__ == "__main__":
    main()
