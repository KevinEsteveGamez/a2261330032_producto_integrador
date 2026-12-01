// Problema 060: Suma de pares e impares hasta N
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema060
    // Declaracion de variables
    Definir i, s_pares, s_impares, n Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: sumar impares y pares por separado con bucles Para
    s_pares <- 0;
    s_impares <- 0;
    Si n >= 1 Entonces
        Para i <- 1 Hasta n Con Paso 2 Hacer
            s_impares <- s_impares + i;
        FinPara
    FinSi
    Si n >= 2 Entonces
        Para i <- 2 Hasta n Con Paso 2 Hacer
            s_pares <- s_pares + i;
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Suma pares: ", s_pares;
    Escribir "Suma impares: ", s_impares;
FinAlgoritmo
