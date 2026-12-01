// Problema 019: Descuento e impuesto en restaurante (2 rangos)
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema019
    // Constantes y variables
    Definir D1, D2, IGV, c, m_d, m_igv, p Como Real;
    D1 <- 0.1;
    D2 <- 0.2;
    IGV <- 0.19;

    // Entrada
    Escribir Sin Saltar "Consumo: ";
    Leer c;

    // Proceso
    Si c <= 100 Entonces
        m_d <- c * D1;
    SiNo
        m_d <- c * D2;
    FinSi
    m_igv <- (c - m_d) * IGV;
    p <- c - m_d + m_igv;

    // Salida
    Escribir "";
    Escribir "Monto descuento: ", m_d;
    Escribir "Impuesto IGV: ", m_igv;
    Escribir "Importe a pagar: ", p;
FinAlgoritmo
