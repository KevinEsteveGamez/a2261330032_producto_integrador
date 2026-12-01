# Problema 010: Conversion de segundos a horas, minutos y segundos
# Capitulo 2: Estructura secuencial


def main():
    # Constantes
    HORA = 3600
    MINUTO = 60

    # Entrada
    t = int(input("Tiempo en segundos: "))

    # Proceso
    h = t // HORA
    t = t % HORA
    m = t // MINUTO
    s = t % MINUTO

    # Salida
    print()
    print(f"Hora: {h}")
    print(f"Minuto: {m}")
    print(f"Segundo: {s}")


if __name__ == "__main__":
    main()
