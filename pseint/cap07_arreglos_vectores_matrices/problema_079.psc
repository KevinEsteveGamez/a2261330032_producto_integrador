// Problema 079: Suma de cada columna de una matriz 4x3
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema079
    // Declaracion de variables y matriz 4x3 (base 1 en PSeInt)
    Definir suma_col0, suma_col1, suma_col2, i, j, matriz Como Entero;
    Dimension matriz[4, 3];

    // Entrada de datos
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Para j <- 1 Hasta 3 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz[i, j];
        FinPara
    FinPara

    // Proceso: acumular la suma de cada columna de la matriz 4x3
    suma_col0 <- 0;
    suma_col1 <- 0;
    suma_col2 <- 0;
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        suma_col0 <- suma_col0 + matriz[i, 1];
        suma_col1 <- suma_col1 + matriz[i, 2];
        suma_col2 <- suma_col2 + matriz[i, 3];
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Suma Col. 0: ", suma_col0;
    Escribir "Suma Col. 1: ", suma_col1;
    Escribir "Suma Col. 2: ", suma_col2;
FinAlgoritmo
