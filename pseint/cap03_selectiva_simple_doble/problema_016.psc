// Problema 016: Mayor de tres numeros enteros
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema016
    // Variables
    Definir n1, n2, n3, m Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero 1: ";
    Leer n1;
    Escribir Sin Saltar "Numero 2: ";
    Leer n2;
    Escribir Sin Saltar "Numero 3: ";
    Leer n3;

    // Proceso
    Si n1 > n2 Entonces
        Si n1 > n3 Entonces
            m <- n1;
        SiNo
            m <- n3;
        FinSi
    SiNo
        Si n2 > n3 Entonces
            m <- n2;
        SiNo
            m <- n3;
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Mayor: ", m;
FinAlgoritmo
