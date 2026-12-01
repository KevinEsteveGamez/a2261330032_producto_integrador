# Problema 021: Tipo de clima segun temperatura
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Entrada
    t = int(input("Temperatura: "))

    # Proceso
    if t < 10:
        c = "FRIO"
    else:
        if t >= 10 and t <= 20:
            c = "NUBLADO"
        else:
            if t >= 21 and t <= 30:
                c = "CALOR"
            else:
                c = "TROPICAL"

    # Salida
    print()
    print(f"Clima: {c}")


if __name__ == "__main__":
    main()
