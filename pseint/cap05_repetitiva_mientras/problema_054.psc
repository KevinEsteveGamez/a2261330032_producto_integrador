// Problema 054: Validar si un numero pertenece a una base
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema054
    // Variables
    Definir num, base, digito Como Entero;
    Definir bandera Como Logico;
    Definir resultado Como Caracter;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;
    Escribir "Base: " Sin Saltar;
    Leer base;

    // Proceso (se controla salida con bandera logica sin usar Salir)
    bandera <- Verdadero;
    Mientras num > 0 Y bandera Hacer
        digito <- num MOD 10;
        num <- trunc(num / 10);
        Si digito >= base Entonces
            bandera <- Falso;
        FinSi
    FinMientras

    Si bandera Entonces
        resultado <- "BASE CORRECTA";
    SiNo
        resultado <- "BASE INCORRECTA";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
