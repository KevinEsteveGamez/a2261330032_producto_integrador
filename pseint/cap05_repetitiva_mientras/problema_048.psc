// Problema 048: Numeros amigos (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema048
    // Variables
    Definir indice, suma1, suma2, num1, num2 Como Entero;
    Definir resultado Como Caracter;

    // Entrada
    Escribir "Numero 1: " Sin Saltar;
    Leer num1;
    Escribir "Numero 2: " Sin Saltar;
    Leer num2;

    // Proceso
    suma1 <- 0;
    indice <- 1;
    Mientras indice <= trunc(num1 / 2) Hacer
        Si num1 MOD indice = 0 Entonces
            suma1 <- suma1 + indice;
        FinSi
        indice <- indice + 1;
    FinMientras

    suma2 <- 0;
    indice <- 1;
    Mientras indice <= trunc(num2 / 2) Hacer
        Si num2 MOD indice = 0 Entonces
            suma2 <- suma2 + indice;
        FinSi
        indice <- indice + 1;
    FinMientras

    Si num1 = suma2 Y num2 = suma1 Entonces
        resultado <- "SON AMIGOS";
    SiNo
        resultado <- "NO SON AMIGOS";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
