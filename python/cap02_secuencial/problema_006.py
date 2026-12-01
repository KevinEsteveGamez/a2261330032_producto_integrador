# Problema 006: Inverso de un numero de 5 digitos
# Capitulo 2: Estructura secuencial


def main():
    # Entrada
    n = int(input("Numero: "))

    # Proceso (4 divisiones sucesivas entre 10)
    r = n % 10
    n = n // 10
    ni = r * 10

    r = n % 10
    n = n // 10
    ni = (ni + r) * 10

    r = n % 10
    n = n // 10
    ni = (ni + r) * 10

    r = n % 10
    n = n // 10
    ni = (ni + r) * 10

    ni = ni + n

    # Salida
    print()
    print(f"Inverso: {ni}")


if __name__ == "__main__":
    main()
