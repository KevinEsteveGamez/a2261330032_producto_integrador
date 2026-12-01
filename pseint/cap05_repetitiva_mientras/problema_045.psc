// Problema 045: Cantidad de digitos de un numero
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema045
    // Variables
    Definir num, cantidad Como Entero;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    cantidad <- 0;
    Mientras num > 0 Hacer
        num <- trunc(num / 10);
        cantidad <- cantidad + 1;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Cant. Digitos: ", cantidad;
FinAlgoritmo
