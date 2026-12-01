# Problema 012: Numero positivo, negativo o neutro
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    n = int(input("Numero: "))

    # Proceso
    r = ""
    if n > 0:
        r = "POSITIVO"
    if n < 0:
        r = "NEGATIVO"
    if n == 0:
        r = "NEUTRO"

    # Salida
    print()
    print(f"Resultado: {r}")


if __name__ == "__main__":
    main()
