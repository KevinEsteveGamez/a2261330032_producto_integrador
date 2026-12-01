// Problema 97: Mayor de dos enteros con funcion Mayor
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

Funcion m <- Mayor(n1, n2)
    Definir m Como Entero;
    m <- 0;
    Si n1 > n2 Entonces
        m <- n1;
    FinSi
    Si n2 > n1 Entonces
        m <- n2;
    FinSi
FinFuncion

Algoritmo Problema097
    // Variables
    Definir n1, n2, m Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero 1: ";
    Leer n1;
    Escribir Sin Saltar "Numero 2: ";
    Leer n2;

    // Proceso
    m <- Mayor(n1, n2);

    // Salida
    Escribir "";
    Escribir "Mayor: ", m;
FinAlgoritmo
