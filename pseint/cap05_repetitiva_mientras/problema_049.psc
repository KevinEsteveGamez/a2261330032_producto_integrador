// Problema 049: Inverso de un numero entero (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema049
    // Variables
    Definir digito, num, inverso Como Entero;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    inverso <- 0;
    Mientras num > 0 Hacer
        digito <- num MOD 10;
        num <- trunc(num / 10);
        inverso <- inverso * 10 + digito;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Inverso: ", inverso;
FinAlgoritmo
