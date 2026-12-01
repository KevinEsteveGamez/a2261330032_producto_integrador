// Problema 003: IGV y precio de venta
// Capitulo 2: Estructura secuencial

Algoritmo Problema003
    // Variables
    Definir vv, igv, pv Como Real;

    // Entrada
    Escribir Sin Saltar "Valor de venta: ";
    Leer vv;

    // Proceso
    igv <- vv * 0.19;
    pv <- vv + igv;

    // Salida
    Escribir "";
    Escribir "IGV: ", igv;
    Escribir "Precio de venta: ", pv;
FinAlgoritmo
