// Problema 051: Cociente y residuo por restas sucesivas
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema051
    // Variables
    Definir numerador, denominador, cociente, residuo Como Entero;

    // Entrada
    Escribir "Numerador: " Sin Saltar;
    Leer numerador;
    Escribir "Denominador: " Sin Saltar;
    Leer denominador;

    // Proceso
    cociente <- 0;
    residuo <- numerador;
    Mientras residuo >= denominador Hacer
        residuo <- residuo - denominador;
        cociente <- cociente + 1;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Cociente: ", cociente;
    Escribir "Residuo: ", residuo;
FinAlgoritmo
