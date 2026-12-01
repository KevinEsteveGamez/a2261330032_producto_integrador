// Problema 89: Determinar si una letra es vocal (usando mayuscula)
// Capitulo 8: Cadenas de caracteres

Algoritmo Problema089
    // Variables
    Definir l Como Caracter;
    Definir r Como Cadena;

    // Entrada
    Escribir Sin Saltar "Letra: ";
    Leer l;

    // Proceso
    l <- Mayusculas(Subcadena(l, 1, 1));
    Si l = "A" O l = "E" O l = "I" O l = "O" O l = "U" Entonces
        r <- "ES VOCAL";
    SiNo
        r <- "NO ES VOCAL";
    FinSi

    // Salida
    Escribir "";
    Escribir "Respuesta: ", r;
FinAlgoritmo
