# Problema 007: Suma de los N primeros numeros enteros positivos
# Capitulo 2: Estructura secuencial


def main():
    # Entrada
    n = int(input("Numero: "))

    # Proceso
    s = (n * (n + 1)) // 2

    # Salida
    print()
    print(f"Suma: {s}")


if __name__ == "__main__":
    main()
