// Problema 002: Cociente y residuo de dos numeros enteros
// Capitulo 2: Estructura secuencial

Algoritmo Problema002
    // Variables
    Definir n1, n2, c, r Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero 1: ";
    Leer n1;
    Escribir Sin Saltar "Numero 2: ";
    Leer n2;

    // Proceso
    c <- trunc(n1 / n2);
    r <- n1 MOD n2;

    // Salida
    Escribir "";
    Escribir "Cociente: ", c;
    Escribir "Residuo: ", r;
FinAlgoritmo
