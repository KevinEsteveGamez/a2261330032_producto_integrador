// Problema 042: Cantidad de enteros en un rango (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema042
    // Variables
    Definir indice, cantidad, numInicial, numFinal Como Entero;

    // Entrada
    Escribir "Num. Inicial: " Sin Saltar;
    Leer numInicial;
    Escribir "Num. Final: " Sin Saltar;
    Leer numFinal;

    // Proceso
    cantidad <- 0;
    indice <- numInicial + 1;
    Mientras indice < numFinal Hacer
        cantidad <- cantidad + 1;
        indice <- indice + 1;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
