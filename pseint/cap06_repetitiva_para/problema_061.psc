// Problema 061: Cuadrado mediante suma de impares
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema061
    // Declaracion de variables
    Definir i, n, cuadrado Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: N^2 = 1 + 3 + 5 + ... + (2*N - 1)
    cuadrado <- 0;
    Si n >= 1 Entonces
        Para i <- 1 Hasta n Con Paso 1 Hacer
            cuadrado <- cuadrado + (2 * i - 1);
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cuadrado: ", cuadrado;
FinAlgoritmo
