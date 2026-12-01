// Problema 067: Factorial de un numero (Para)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema067
    // Declaracion de variables
    Definir n, factorial, i Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: calcular el factorial 1 * 2 * ... * n
    factorial <- 1;
    Si n >= 1 Entonces
        Para i <- 1 Hasta n Con Paso 1 Hacer
            factorial <- factorial * i;
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Factorial: ", factorial;
FinAlgoritmo
