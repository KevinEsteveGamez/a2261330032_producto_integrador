// Problema 013: Determinar si un caracter es vocal
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema013
    // Variables
    Definir c Como Caracter;
    Definir r Como Cadena;

    // Entrada
    Escribir Sin Saltar "Caracter: ";
    Leer c;

    // Proceso
    r <- "NO ES VOCAL";
    Si c = "a" O c = "A" Entonces
        r <- "ES VOCAL";
    FinSi
    Si c = "e" O c = "E" Entonces
        r <- "ES VOCAL";
    FinSi
    Si c = "i" O c = "I" Entonces
        r <- "ES VOCAL";
    FinSi
    Si c = "o" O c = "O" Entonces
        r <- "ES VOCAL";
    FinSi
    Si c = "u" O c = "U" Entonces
        r <- "ES VOCAL";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", r;
FinAlgoritmo
