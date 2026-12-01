// Problema 050: Numero cubo perfecto (Armstrong)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema050
    // Variables
    Definir temporal, digito, suma, num Como Entero;
    Definir resultado Como Caracter;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    suma <- 0;
    temporal <- num;
    Mientras temporal > 0 Hacer
        digito <- temporal MOD 10;
        temporal <- trunc(temporal / 10);
        suma <- suma + (digito * digito * digito);
    FinMientras

    Si num = suma Entonces
        resultado <- "CUBO PERFECTO";
    SiNo
        resultado <- "NO ES CUBO PERFECTO";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
