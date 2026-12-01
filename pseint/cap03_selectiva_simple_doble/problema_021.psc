// Problema 021: Tipo de clima segun temperatura
// Capitulo 3: Estructura selectiva simple y doble

Algoritmo Problema021
    // Variables
    Definir t Como Entero;
    Definir c Como Cadena;

    // Entrada
    Escribir Sin Saltar "Temperatura: ";
    Leer t;

    // Proceso
    Si t < 10 Entonces
        c <- "FRIO";
    SiNo
        Si t >= 10 Y t <= 20 Entonces
            c <- "NUBLADO";
        SiNo
            Si t >= 21 Y t <= 30 Entonces
                c <- "CALOR";
            SiNo
                c <- "TROPICAL";
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Clima: ", c;
FinAlgoritmo
