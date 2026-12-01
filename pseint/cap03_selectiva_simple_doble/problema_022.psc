// Problema 022: Descuento o recargo segun cliente y forma de pago
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema022
    // Constantes y variables
    Definir DESC_G, DESC_A, REC_G, REC_A, mc, m, tp Como Real;
    Definir tc, fp Como Caracter;
    Definir r Como Cadena;
    DESC_G <- 0.15;
    DESC_A <- 0.20;
    REC_G <- 0.10;
    REC_A <- 0.05;

    // Entrada
    Escribir Sin Saltar "Monto de compra: ";
    Leer mc;
    Escribir Sin Saltar "Tipo de cliente: ";
    Leer tc;
    Escribir Sin Saltar "Forma de pago: ";
    Leer fp;

    // Proceso
    Si tc = "G" Entonces
        Si fp = "C" Entonces
            m <- mc * DESC_G;
            tp <- mc - m;
            r <- "DESCUENTO 15%";
        SiNo
            m <- mc * REC_G;
            tp <- mc + m;
            r <- "RECARGO 10%";
        FinSi
    SiNo
        Si fp = "C" Entonces
            m <- mc * DESC_A;
            tp <- mc - m;
            r <- "DESCUENTO 20%";
        SiNo
            m <- mc * REC_A;
            tp <- mc + m;
            r <- "RECARGO 5%";
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir r, ": ", m;
    Escribir "Total a pagar: ", tp;
FinAlgoritmo
