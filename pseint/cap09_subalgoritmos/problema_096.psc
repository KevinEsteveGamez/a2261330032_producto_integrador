// Problema 96: Suma de dos enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

Funcion s <- Sumar(num1, num2)
    Definir s Como Entero;
    s <- num1 + num2;
FinFuncion

Algoritmo Problema096
    // Variables
    Definir n1, n2, s Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero 1: ";
    Leer n1;
    Escribir Sin Saltar "Numero 2: ";
    Leer n2;

    // Proceso
    s <- Sumar(n1, n2);

    // Salida
    Escribir "";
    Escribir "Suma: ", s;
FinAlgoritmo
