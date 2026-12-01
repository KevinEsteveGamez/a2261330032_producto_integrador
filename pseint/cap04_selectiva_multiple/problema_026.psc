// Problema 026: Estacion del anio por numero (1 a 4)
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema026
    // Variables
    Definir num Como Entero;
    Definir estacion Como Caracter;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    estacion <- "";
    Segun num Hacer
        1:
            estacion <- "VERANO";
        2:
            estacion <- "OTONO";
        3:
            estacion <- "INVIERNO";
        4:
            estacion <- "PRIMAVERA";
        De Otro Modo:
            estacion <- "";
    FinSegun

    // Salida
    Escribir "";
    Escribir "Estacion: ", estacion;
FinAlgoritmo
