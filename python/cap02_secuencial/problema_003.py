# Problema 003: IGV y precio de venta
# Capitulo 2: Estructura secuencial


def main():
    # Entrada
    vv = float(input("Valor de venta: "))

    # Proceso
    igv = vv * 0.19
    pv = vv + igv

    # Salida
    print()
    print(f"IGV: {igv}")
    print(f"Precio de venta: {pv}")


if __name__ == "__main__":
    main()
