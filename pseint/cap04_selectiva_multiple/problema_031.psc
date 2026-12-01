// Problema 031: Categoria de un alumno segun promedio
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema031
    // Variables
    Definir promedio Como Entero;
    Definir categoria Como Caracter;

    // Entrada
    Escribir "Promedio: " Sin Saltar;
    Leer promedio;

    // Proceso
    categoria <- "";
    Si promedio >= 0 Y promedio <= 5 Entonces
        categoria <- "PESIMO";
    SiNo
        Si promedio >= 6 Y promedio <= 10 Entonces
            categoria <- "MALO";
        SiNo
            Si promedio >= 11 Y promedio <= 14 Entonces
                categoria <- "REGULAR";
            SiNo
                Si promedio >= 15 Y promedio <= 17 Entonces
                    categoria <- "BUENO";
                SiNo
                    Si promedio >= 18 Y promedio <= 20 Entonces
                        categoria <- "EXCELENTE";
                    FinSi
                FinSi
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Categoria: ", categoria;
FinAlgoritmo
