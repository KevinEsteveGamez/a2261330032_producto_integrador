// Problema 032: Estacion del anio segun dia y mes
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema032
    // Variables
    Definir dia, mes Como Entero;
    Definir estacion Como Caracter;

    // Entrada
    Escribir "Dia: " Sin Saltar;
    Leer dia;
    Escribir "Mes: " Sin Saltar;
    Leer mes;

    // Proceso
    estacion <- "";
    Segun mes Hacer
        1, 2, 3:
            estacion <- "VERANO";
            Si mes = 3 Y dia > 20 Entonces
                estacion <- "OTONO";
            FinSi
        4, 5, 6:
            estacion <- "OTONO";
            Si mes = 6 Y dia > 21 Entonces
                estacion <- "INVIERNO";
            FinSi
        7, 8, 9:
            estacion <- "INVIERNO";
            Si mes = 9 Y dia > 22 Entonces
                estacion <- "PRIMAVERA";
            FinSi
        10, 11, 12:
            estacion <- "PRIMAVERA";
            Si mes = 12 Y dia > 20 Entonces
                estacion <- "VERANO";
            FinSi
        De Otro Modo:
            estacion <- "";
    FinSegun

    // Salida
    Escribir "";
    Escribir "Estacion: ", estacion;
FinAlgoritmo
