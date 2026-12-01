# Problema 011: Mayor de dos numeros enteros
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    n1 = int(input("Numero 1: "))
    n2 = int(input("Numero 2: "))

    # Proceso
    m = 0
    if n1 > n2:
        m = n1
    if n2 > n1:
        m = n2

    # Salida
    print()
    print(f"Mayor: {m}")


if __name__ == "__main__":
    main()
