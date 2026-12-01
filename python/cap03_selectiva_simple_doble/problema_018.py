# Problema 018: Ordenar tres numeros (mayor, intermedio y menor)
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    n1 = int(input("Numero 1: "))
    n2 = int(input("Numero 2: "))
    n3 = int(input("Numero 3: "))

    # Proceso
    if n1 > n2 and n1 > n3:
        mayor = n1
    else:
        if n2 > n1 and n2 > n3:
            mayor = n2
        else:
            mayor = n3

    if n1 < n2 and n1 < n3:
        menor = n1
    else:
        if n2 < n1 and n2 < n3:
            menor = n2
        else:
            menor = n3

    inter = (n1 + n2 + n3) - (mayor + menor)

    # Salida
    print()
    print(f"Mayor: {mayor}")
    print(f"Intermedio: {inter}")
    print(f"Menor: {menor}")


if __name__ == "__main__":
    main()
