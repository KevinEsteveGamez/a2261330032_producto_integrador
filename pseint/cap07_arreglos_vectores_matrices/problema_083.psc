// Problema 083: Numero mayor en una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema083
    // Declaracion de variables y matriz 3x2 (base 1 en PSeInt)
    Definir mayor, i, j, matriz Como Entero;
    Dimension matriz[3, 2];

    // Entrada de datos
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz[i, j];
        FinPara
    FinPara

    // Proceso: inicializar mayor con el primer elemento y buscar el maximo
    mayor <- matriz[1, 1];
    Para i <- 1 Hasta 3 Con Paso 1 Hacer
        Para j <- 1 Hasta 2 Con Paso 1 Hacer
            Si matriz[i, j] > mayor Entonces
                mayor <- matriz[i, j];
            FinSi
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Mayor: ", mayor;
FinAlgoritmo
