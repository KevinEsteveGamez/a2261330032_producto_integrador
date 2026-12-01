# Problema 002: Cociente y residuo de dos numeros enteros
# Capitulo 2: Estructura secuencial


def main():
    # Entrada
    n1 = int(input("Numero 1: "))
    n2 = int(input("Numero 2: "))

    # Proceso
    c = n1 // n2
    r = n1 % n2

    # Salida
    print()
    print(f"Cociente: {c}")
    print(f"Residuo: {r}")


if __name__ == "__main__":
    main()
