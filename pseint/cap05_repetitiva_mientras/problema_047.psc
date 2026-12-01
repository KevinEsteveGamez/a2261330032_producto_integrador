// Problema 047: Digito mayor de un numero
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema047
    // Variables
    Definir digito, mayor, num Como Entero;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    mayor <- 0;
    Mientras num > 0 Hacer
        digito <- num MOD 10;
        Si digito > mayor Entonces
            mayor <- digito;
        FinSi
        num <- trunc(num / 10);
    FinMientras

    // Salida
    Escribir "";
    Escribir "Digito mayor: ", mayor;
FinAlgoritmo
