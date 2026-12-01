// Problema 033: Facultad de ingreso segun puntaje
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema033
    // Variables
    Definir puntaje Como Entero;
    Definir facultad Como Caracter;

    // Entrada
    Escribir "Puntaje: " Sin Saltar;
    Leer puntaje;

    // Proceso
    Si puntaje >= 70 Y puntaje <= 79 Entonces
        facultad <- "CIENCIAS";
    SiNo
        Si puntaje >= 80 Y puntaje <= 89 Entonces
            facultad <- "INDUSTRIAL";
        SiNo
            Si puntaje >= 90 Y puntaje <= 99 Entonces
                facultad <- "ELECTRONICA";
            SiNo
                Si puntaje >= 100 Entonces
                    facultad <- "SISTEMAS";
                SiNo
                    facultad <- "NINGUNA";
                FinSi
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Facultad: ", facultad;
FinAlgoritmo
