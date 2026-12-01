// Problema 046: Cantidad de digitos pares de un numero
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema046
    // Variables
    Definir digito, cantidad, num Como Entero;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    cantidad <- 0;
    Mientras num > 0 Hacer
        digito <- num MOD 10;
        Si digito MOD 2 = 0 Entonces
            cantidad <- cantidad + 1;
        FinSi
        num <- trunc(num / 10);
    FinMientras

    // Salida
    Escribir "";
    Escribir "Cant. Digito pares: ", cantidad;
FinAlgoritmo
