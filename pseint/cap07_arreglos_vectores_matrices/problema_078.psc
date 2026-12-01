// Problema 078: Suma de elementos de una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema078
    // Declaracion de variables y matriz 3x2 (base 1 en PSeInt)
    Definir suma, i, j, matriz Como Entero;
    Dimension matriz[3, 2];

    // Entrada de datos
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz[i, j];
        FinPara
    FinPara

    // Proceso: sumar todos los elementos de la matriz 3x2
    suma <- 0;
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            suma <- suma + matriz[i, j];
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Suma: ", suma;
FinAlgoritmo
