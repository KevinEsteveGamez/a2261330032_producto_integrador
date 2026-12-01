// Problema 085: Ordenar todos los elementos de una matriz 3x3
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema085
    // Declaracion de variables, matriz 3x3 y vector auxiliar (base 1 en PSeInt)
    Definir temporal, i, j, idx, limite_sup, matriz, vector_aux Como Entero;
    Dimension matriz[3, 3], vector_aux[9];

    // Entrada de datos
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 3 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz[i, j];
        FinPara
    FinPara

    // Proceso: aplanar la matriz 3x3 en un vector de 9 elementos
    idx <- 1;
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 3 Con Paso 1 Hacer
            vector_aux[idx] <- matriz[i, j];
            idx <- idx + 1;
        FinPara
    FinPara

    // Ordenamiento burbuja sobre el vector auxiliar
    limite_sup <- 9;
    Para i <- 1 Hasta limite_sup - 1 Con Paso 1 Hacer
        Para j <- 1 Hasta limite_sup - 1 Con Paso 1 Hacer
            Si vector_aux[j] > vector_aux[j + 1] Entonces
                temporal <- vector_aux[j + 1];
                vector_aux[j + 1] <- vector_aux[j];
                vector_aux[j] <- temporal;
            FinSi
        FinPara
    FinPara

    // Regresar el vector ordenado a la matriz 3x3
    idx <- 1;
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 3 Con Paso 1 Hacer
            matriz[i, j] <- vector_aux[idx];
            idx <- idx + 1;
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Ordenado";
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 3 Con Paso 1 Hacer
            Escribir "Numero (", i - 1, ",", j - 1, "): ", matriz[i, j];
        FinPara
    FinPara
FinAlgoritmo
