// Problema 025: Hora del siguiente segundo
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema025
    // Variables
    Definir h, m, s Como Entero;

    // Entrada
    Escribir Sin Saltar "Hora: ";
    Leer h;
    Escribir Sin Saltar "Minuto: ";
    Leer m;
    Escribir Sin Saltar "Segundo: ";
    Leer s;

    // Proceso
    s <- s + 1;
    Si s = 60 Entonces
        s <- 0;
        m <- m + 1;
        Si m = 60 Entonces
            m <- 0;
            h <- h + 1;
            Si h = 24 Entonces
                h <- 0;
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Hora: ", h;
    Escribir "Minuto: ", m;
    Escribir "Segundo: ", s;
FinAlgoritmo
