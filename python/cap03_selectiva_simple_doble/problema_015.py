# Problema 015: Numero par o impar
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    n = int(input("Numero: "))

    # Proceso
    if n % 2 == 0:
        r = "PAR"
    else:
        r = "IMPAR"

    # Salida
    print()
    print(f"Resultado: {r}")


if __name__ == "__main__":
    main()
