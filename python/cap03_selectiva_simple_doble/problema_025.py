# Problema 025: Hora del siguiente segundo
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    h = int(input("Hora: "))
    m = int(input("Minuto: "))
    s = int(input("Segundo: "))

    # Proceso
    s = s + 1
    if s == 60:
        s = 0
        m = m + 1
        if m == 60:
            m = 0
            h = h + 1
            if h == 24:
                h = 0

    # Salida
    print()
    print(f"Hora: {h}")
    print(f"Minuto: {m}")
    print(f"Segundo: {s}")


if __name__ == "__main__":
    main()
