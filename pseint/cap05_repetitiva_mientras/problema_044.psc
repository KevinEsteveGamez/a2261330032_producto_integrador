// Problema 044: Cantidad de multiplos de 5 hasta N (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema044
    // Variables
    Definir indice, cantidad, num Como Entero;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    cantidad <- 0;
    indice <- 1;
    Mientras indice <= num Hacer
        Si indice MOD 5 = 0 Entonces
            cantidad <- cantidad + 1;
        FinSi
        indice <- indice + 1;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
