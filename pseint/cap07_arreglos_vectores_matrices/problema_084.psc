// Problema 084: Ordenar cada columna de una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema084
    // Declaracion de variables y matriz 3x2 (base 1 en PSeInt)
    Definir temporal, i, j, limite_sup, matriz Como Entero;
    Dimension matriz[3, 2];

    // Entrada de datos
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz[i, j];
        FinPara
    FinPara

    // Proceso: ordenar cada columna mediante metodo burbuja
    limite_sup <- 3;
    Para i <- 1 Hasta limite_sup - 1 Con Paso 1 Hacer
        Para j <- 1 Hasta limite_sup - 1 Con Paso 1 Hacer
            Si matriz[j, 1] > matriz[j + 1, 1] Entonces
                temporal <- matriz[j, 1];
                matriz[j, 1] <- matriz[j + 1, 1];
                matriz[j + 1, 1] <- temporal;
            FinSi
            Si matriz[j, 2] > matriz[j + 1, 2] Entonces
                temporal <- matriz[j, 2];
                matriz[j, 2] <- matriz[j + 1, 2];
                matriz[j + 1, 2] <- temporal;
            FinSi
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Ordenado por columnas";
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir "Numero (", i - 1, ",", j - 1, "): ", matriz[i, j];
        FinPara
    FinPara
FinAlgoritmo
