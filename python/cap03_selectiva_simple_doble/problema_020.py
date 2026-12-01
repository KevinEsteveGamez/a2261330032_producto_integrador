# Problema 020: Descuento e impuesto en restaurante (3 rangos)
# Capitulo 3: Estructura selectiva simple y doble


def main():
    # Constantes
    D1 = 0.1
    D2 = 0.2
    D3 = 0.3
    IGV = 0.19

    # Entrada
    c = float(input("Consumo: "))

    # Proceso
    if c > 200.0:
        m_d = c * D3
    else:
        if c > 100.0:
            m_d = c * D2
        else:
            m_d = c * D1
    m_igv = (c - m_d) * IGV
    p = c - m_d + m_igv

    # Salida
    print()
    print(f"Monto descuento: {m_d}")
    print(f"Impuesto IGV: {m_igv}")
    print(f"Importe a pagar: {p}")


if __name__ == "__main__":
    main()
