// Problema 053: Determinar si un numero es primo (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema053
    // Variables
    Definir num, indice Como Entero;
    Definir bandera Como Logico;
    Definir respuesta Como Caracter;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso (se controla salida con bandera logica sin usar Salir)
    bandera <- Verdadero;
    Si num < 2 Entonces
        bandera <- Falso;
    FinSi

    indice <- 2;
    Mientras indice <= trunc(num / 2) Y bandera Hacer
        Si num MOD indice = 0 Entonces
            bandera <- Falso;
        FinSi
        indice <- indice + 1;
    FinMientras

    Si bandera Entonces
        respuesta <- "ES PRIMO";
    SiNo
        respuesta <- "NO ES PRIMO";
    FinSi

    // Salida
    Escribir "";
    Escribir "Respuesta: ", respuesta;
FinAlgoritmo
