// Problema 024: Ecuacion de segundo grado (raices reales)
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema024
    // Variables
    Definir a, b, c, d, x1, x2 Como Real;

    // Entrada
    Escribir Sin Saltar "a: ";
    Leer a;
    Escribir Sin Saltar "b: ";
    Leer b;
    Escribir Sin Saltar "c: ";
    Leer c;

    // Proceso
    d <- (b ^ 2) - 4 * a * c;
    Si a <> 0 Y d >= 0 Entonces
        x1 <- (-b + raiz(d)) / (2 * a);
        x2 <- (-b - raiz(d)) / (2 * a);
    SiNo
        x1 <- 0;
        x2 <- 0;
    FinSi

    // Salida
    Escribir "";
    Escribir "x1: ", x1;
    Escribir "x2: ", x2;
FinAlgoritmo
