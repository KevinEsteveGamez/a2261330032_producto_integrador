// Problema 010: Conversion de segundos a horas, minutos y segundos
// Capitulo 2: Estructura secuencial

Algoritmo Problema010
    // Constantes y variables
    Definir HORA, MINUTO, t, h, m, s Como Entero;
    HORA <- 3600;
    MINUTO <- 60;

    // Entrada
    Escribir Sin Saltar "Tiempo en segundos: ";
    Leer t;

    // Proceso
    h <- trunc(t / HORA);
    t <- t MOD HORA;
    m <- trunc(t / MINUTO);
    s <- t MOD MINUTO;

    // Salida
    Escribir "";
    Escribir "Hora: ", h;
    Escribir "Minuto: ", m;
    Escribir "Segundo: ", s;
FinAlgoritmo
