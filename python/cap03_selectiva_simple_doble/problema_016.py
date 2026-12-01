# Problema 016: Mayor de tres numeros enteros
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    n1 = int(input("Numero 1: "))
    n2 = int(input("Numero 2: "))
    n3 = int(input("Numero 3: "))

    # Proceso
    if n1 > n2:
        if n1 > n3:
            m = n1
        else:
            m = n3
    else:
        if n2 > n3:
            m = n2
        else:
            m = n3

    # Salida
    print()
    print(f"Mayor: {m}")


if __name__ == "__main__":
    main()
