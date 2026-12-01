// Problema 027: Digito en letras (0 al 9)
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema027
    // Variables
    Definir num Como Entero;
    Definir letra Como Caracter;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    letra <- "";
    Segun num Hacer
        0:
            letra <- "CERO";
        1:
            letra <- "UNO";
        2:
            letra <- "DOS";
        3:
            letra <- "TRES";
        4:
            letra <- "CUATRO";
        5:
            letra <- "CINCO";
        6:
            letra <- "SEIS";
        7:
            letra <- "SIETE";
        8:
            letra <- "OCHO";
        9:
            letra <- "NUEVE";
        De Otro Modo:
            letra <- "";
    FinSegun

    // Salida
    Escribir "";
    Escribir "Letra: ", letra;
FinAlgoritmo
