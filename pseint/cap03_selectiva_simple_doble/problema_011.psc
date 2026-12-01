// Problema 011: Mayor de dos numeros enteros
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema011
    // Variables
    Definir n1, n2, m Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero 1: ";
    Leer n1;
    Escribir Sin Saltar "Numero 2: ";
    Leer n2;

    // Proceso
    m <- 0;
    Si n1 > n2 Entonces
        m <- n1;
    FinSi
    Si n2 > n1 Entonces
        m <- n2;
    FinSi

    // Salida
    Escribir "";
    Escribir "Mayor: ", m;
FinAlgoritmo
