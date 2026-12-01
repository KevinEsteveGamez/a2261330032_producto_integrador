// Problema 023: Ecuacion de primer grado
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema023
    // Variables
    Definir a, b, x Como Real;

    // Entrada
    Escribir Sin Saltar "a: ";
    Leer a;
    Escribir Sin Saltar "b: ";
    Leer b;

    // Proceso
    Si a <> 0 Entonces
        x <- -b / a;
    SiNo
        x <- 0;
    FinSi

    // Salida
    Escribir "";
    Escribir "x: ", x;
FinAlgoritmo
