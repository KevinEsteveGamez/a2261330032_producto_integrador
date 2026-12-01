// Problema 012: Numero positivo, negativo o neutro
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema012
    // Variables
    Definir n Como Entero;
    Definir r Como Cadena;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso
    r <- "";
    Si n > 0 Entonces
        r <- "POSITIVO";
    FinSi
    Si n < 0 Entonces
        r <- "NEGATIVO";
    FinSi
    Si n = 0 Entonces
        r <- "NEUTRO";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", r;
FinAlgoritmo
