// Problema 043: Cantidad de pares en un rango (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema043
    // Variables
    Definir indice, cantPares, numInicial, numFinal Como Entero;

    // Entrada
    Escribir "Num. Inicial: " Sin Saltar;
    Leer numInicial;
    Escribir "Num. Final: " Sin Saltar;
    Leer numFinal;

    // Proceso
    cantPares <- 0;
    indice <- numInicial + 1;
    Mientras indice < numFinal Hacer
        Si indice MOD 2 = 0 Entonces
            cantPares <- cantPares + 1;
        FinSi
        indice <- indice + 1;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Cant. Pares: ", cantPares;
FinAlgoritmo
