// Problema 008: Interes compuesto
// Capitulo 2: Estructura secuencial

Algoritmo Problema008
    // Variables
    Definir c, r, t, i, m Como Real;

    // Entrada
    Escribir Sin Saltar "Capital: ";
    Leer c;
    Escribir Sin Saltar "Tasa de interes: ";
    Leer r;
    Escribir Sin Saltar "Tiempo: ";
    Leer t;

    // Proceso
    m <- ((1 + r / 100) ^ t) * c;
    i <- m - c;

    // Salida
    Escribir "";
    Escribir "Interes: ", i;
    Escribir "Monto: ", m;
FinAlgoritmo
