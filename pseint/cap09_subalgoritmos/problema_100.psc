// Problema 100: Factorial con funcion Factorial
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

Funcion f <- Factorial(num)
    Definir f, i Como Entero;
    f <- 1;
    Para i <- 1 Hasta num Con Paso 1 Hacer
        f <- f * i;
    FinPara
FinFuncion

Algoritmo Problema100
    // Variables
    Definir n, f Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso
    f <- Factorial(n);

    // Salida
    Escribir "";
    Escribir "Factorial: ", f;
FinAlgoritmo
