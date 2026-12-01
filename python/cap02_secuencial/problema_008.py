# Problema 008: Interes compuesto
# Capitulo 2: Estructura secuencial


def main():
    # Entrada
    c = float(input("Capital: "))
    r = float(input("Tasa de interes: "))
    t = float(input("Tiempo: "))

    # Proceso
    m = ((1.0 + r / 100.0) ** t) * c
    i = m - c

    # Salida
    print()
    print(f"Interes: {i:.3f}")
    print(f"Monto: {m:.3f}")


if __name__ == "__main__":
    main()
