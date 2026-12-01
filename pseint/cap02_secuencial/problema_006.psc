// Problema 006: Inverso de un numero de 5 digitos
// Capitulo 2: Estructura secuencial

Algoritmo Problema006
    // Variables
    Definir n, ni, r Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso (4 divisiones sucesivas entre 10)
    r <- n MOD 10;
    n <- trunc(n / 10);
    ni <- r * 10;

    r <- n MOD 10;
    n <- trunc(n / 10);
    ni <- (ni + r) * 10;

    r <- n MOD 10;
    n <- trunc(n / 10);
    ni <- (ni + r) * 10;

    r <- n MOD 10;
    n <- trunc(n / 10);
    ni <- (ni + r) * 10;

    ni <- ni + n;

    // Salida
    Escribir "";
    Escribir "Inverso: ", ni;
FinAlgoritmo
