// Problema 014: Multiplo de 3 y 5
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema014
    // Variables
    Definir n Como Entero;
    Definir r Como Cadena;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso
    Si n MOD 3 = 0 Y n MOD 5 = 0 Entonces
        r <- "SI ES MULTIPLO DE 3 Y 5";
    SiNo
        r <- "NO ES MULTIPLO DE 3 Y 5";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", r;
FinAlgoritmo
