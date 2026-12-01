# Problema 024: Ecuacion de segundo grado (raices reales)
# Capitulo 3: Estructura selectiva simple y doble

import math


def main():
    # Entrada
    a = float(input("a: "))
    b = float(input("b: "))
    c = float(input("c: "))

    # Proceso
    d = (b ** 2) - 4.0 * a * c
    if a != 0.0 and d >= 0.0:
        x1 = (-b + math.sqrt(d)) / (2.0 * a)
        x2 = (-b - math.sqrt(d)) / (2.0 * a)
    else:
        x1 = 0.0
        x2 = 0.0

    # Salida
    print()
    print(f"x1: {x1}")
    print(f"x2: {x2}")


if __name__ == "__main__":
    main()
