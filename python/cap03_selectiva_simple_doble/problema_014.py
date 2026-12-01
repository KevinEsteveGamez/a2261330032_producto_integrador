# Problema 014: Multiplo de 3 y 5
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    n = int(input("Numero: "))

    # Proceso
    if n % 3 == 0 and n % 5 == 0:
        r = "SI ES MULTIPLO DE 3 Y 5"
    else:
        r = "NO ES MULTIPLO DE 3 Y 5"

    # Salida
    print()
    print(f"Resultado: {r}")


if __name__ == "__main__":
    main()
