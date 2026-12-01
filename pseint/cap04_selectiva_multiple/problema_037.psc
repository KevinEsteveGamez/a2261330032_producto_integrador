// Problema 037: Puntaje en el lanzamiento de tres dados
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema037
    // Variables
    Definir dado1, dado2, dado3 Como Entero;
    Definir premio Como Caracter;

    // Entrada
    Escribir "Dado 1: " Sin Saltar;
    Leer dado1;
    Escribir "Dado 2: " Sin Saltar;
    Leer dado2;
    Escribir "Dado 3: " Sin Saltar;
    Leer dado3;

    // Proceso
    Si dado1 = 6 Y dado2 = 6 Y dado3 = 6 Entonces
        premio <- "ORO";
    SiNo
        Si (dado1 = 6 Y dado2 = 6) O (dado1 = 6 Y dado3 = 6) O (dado2 = 6 Y dado3 = 6) Entonces
            premio <- "PLATA";
        SiNo
            Si dado1 = 6 O dado2 = 6 O dado3 = 6 Entonces
                premio <- "BRONCE";
            SiNo
                premio <- "PERDIO";
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Premio: ", premio;
FinAlgoritmo
