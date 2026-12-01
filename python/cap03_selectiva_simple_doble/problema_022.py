# Problema 022: Descuento o recargo segun cliente y forma de pago
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Constantes
    DESC_G = 0.15
    DESC_A = 0.20
    REC_G = 0.10
    REC_A = 0.05

    # Entrada
    mc = float(input("Monto de compra: "))
    tc = input("Tipo de cliente: ").strip()[0]
    fp = input("Forma de pago: ").strip()[0]

    # Proceso
    if tc == "G":
        if fp == "C":
            m = mc * DESC_G
            tp = mc - m
            r = "DESCUENTO 15%"
        else:
            m = mc * REC_G
            tp = mc + m
            r = "RECARGO 10%"
    else:
        if fp == "C":
            m = mc * DESC_A
            tp = mc - m
            r = "DESCUENTO 20%"
        else:
            m = mc * REC_A
            tp = mc + m
            r = "RECARGO 5%"

    # Salida
    print()
    print(f"{r}: {m}")
    print(f"Total a pagar: {tp}")


if __name__ == "__main__":
    main()
