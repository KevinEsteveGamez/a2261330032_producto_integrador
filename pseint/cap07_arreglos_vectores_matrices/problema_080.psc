// Problema 080: Cantidad de pares e impares en una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema080
    // Declaracion de variables y matriz 3x2 (base 1 en PSeInt)
    Definir cant_pares, cant_impares, i, j, matriz Como Entero;
    Dimension matriz[3, 2];

    // Entrada de datos
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz[i, j];
        FinPara
    FinPara

    // Proceso: contar elementos pares e impares de la matriz
    cant_pares <- 0;
    cant_impares <- 0;
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Si matriz[i, j] MOD 2 = 0 Entonces
                cant_pares <- cant_pares + 1;
            SiNo
                cant_impares <- cant_impares + 1;
            FinSi
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Cant. Pares: ", cant_pares;
    Escribir "Cant. Impares: ", cant_impares;
FinAlgoritmo
