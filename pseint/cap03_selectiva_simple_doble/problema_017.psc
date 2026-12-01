// Problema 017: Doble si es impar o triple si es par
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema017
    // Variables
    Definir n, r Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso
    Si NO (n MOD 2 = 0) Entonces
        r <- n * 2;
    SiNo
        r <- n * 3;
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", r;
FinAlgoritmo
