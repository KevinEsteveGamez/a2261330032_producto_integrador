// Problema 052: Numero capicua
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema052
    // Variables
    Definir num, inverso, digito, temporal Como Entero;
    Definir resultado Como Caracter;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    inverso <- 0;
    temporal <- num;
    Mientras temporal > 0 Hacer
        digito <- temporal MOD 10;
        temporal <- trunc(temporal / 10);
        inverso <- inverso * 10 + digito;
    FinMientras

    Si num = inverso Entonces
        resultado <- "ES CAPICUA";
    SiNo
        resultado <- "NO ES CAPICUA";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
