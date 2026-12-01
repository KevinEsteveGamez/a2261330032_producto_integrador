// Problema 030: Estacion del anio segun numero de mes
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema030
    // Variables
    Definir mes Como Entero;
    Definir estacion Como Caracter;

    // Entrada
    Escribir "Mes: " Sin Saltar;
    Leer mes;

    // Proceso
    estacion <- "";
    Segun mes Hacer
        1, 2, 3:
            estacion <- "VERANO";
        4, 5, 6:
            estacion <- "OTONO";
        7, 8, 9:
            estacion <- "INVIERNO";
        10, 11, 12:
            estacion <- "PRIMAVERA";
        De Otro Modo:
            estacion <- "";
    FinSegun

    // Salida
    Escribir "";
    Escribir "Estacion: ", estacion;
FinAlgoritmo
