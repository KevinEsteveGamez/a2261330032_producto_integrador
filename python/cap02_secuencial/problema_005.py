# Problema 005: Radicacion de raiz n-esima de a
# Capitulo 2: Estructura secuencial


def main():
    # Entrada
    a = int(input("a: "))
    n = int(input("n: "))

    # Proceso
    r = round(a ** (1.0 / n))

    # Salida
    print()
    print(f"Radicacion: {r}")


if __name__ == "__main__":
    main()
