# Problema 017: Doble si es impar o triple si es par
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    n = int(input("Numero: "))

    # Proceso
    if not (n % 2 == 0):
        r = n * 2
    else:
        r = n * 3

    # Salida
    print()
    print(f"Resultado: {r}")


if __name__ == "__main__":
    main()
