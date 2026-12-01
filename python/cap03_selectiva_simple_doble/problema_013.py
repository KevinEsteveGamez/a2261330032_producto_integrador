# Problema 013: Determinar si un caracter es vocal
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    c = input("Caracter: ").strip()[0]

    # Proceso
    r = "NO ES VOCAL"
    if c == "a" or c == "A":
        r = "ES VOCAL"
    if c == "e" or c == "E":
        r = "ES VOCAL"
    if c == "i" or c == "I":
        r = "ES VOCAL"
    if c == "o" or c == "O":
        r = "ES VOCAL"
    if c == "u" or c == "U":
        r = "ES VOCAL"

    # Salida
    print()
    print(f"Resultado: {r}")


if __name__ == "__main__":
    main()
