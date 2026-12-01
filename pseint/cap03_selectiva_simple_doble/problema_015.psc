// Problema 015: Numero par o impar
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema015
    // Variables
    Definir n Como Entero;
    Definir r Como Cadena;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso
    Si n MOD 2 = 0 Entonces
        r <- "PAR";
    SiNo
        r <- "IMPAR";
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", r;
FinAlgoritmo
