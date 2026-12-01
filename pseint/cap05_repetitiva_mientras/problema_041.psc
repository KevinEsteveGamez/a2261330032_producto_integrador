// Problema 041: Suma de los primeros N numeros naturales (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema041
    // Variables
    Definir indice, num, suma Como Entero;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    suma <- 0;
    indice <- 1;
    Mientras indice <= num Hacer
        suma <- suma + indice;
        indice <- indice + 1;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Suma: ", suma;
FinAlgoritmo
