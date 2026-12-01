// Problema 082: Suma de dos matrices 2x2
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema082
    // Declaracion de variables y matrices 2x2 (base 1 en PSeInt)
    Definir i, j, matriz_a, matriz_b, matriz_c Como Entero;
    Dimension matriz_a[2, 2], matriz_b[2, 2], matriz_c[2, 2];

    // Entrada de datos de la matriz A
    Escribir "Arreglo A";
    Escribir "==========";
    Para i <- 1 Hasta 2 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz_a[i, j];
        FinPara
    FinPara

    // Entrada de datos de la matriz B
    Escribir "";
    Escribir "Arreglo B";
    Escribir "==========";
    Para i <- 1 Hasta 2 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz_b[i, j];
        FinPara
    FinPara

    // Proceso: sumar matriz A y matriz B en matriz C
    Para i <- 1 Hasta 2 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            matriz_c[i, j] <- matriz_a[i, j] + matriz_b[i, j];
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Arreglo C";
    Escribir "==========";
    Para i <- 1 Hasta 2 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir "Numero (", i - 1, ",", j - 1, "): ", matriz_c[i, j];
        FinPara
    FinPara
FinAlgoritmo
