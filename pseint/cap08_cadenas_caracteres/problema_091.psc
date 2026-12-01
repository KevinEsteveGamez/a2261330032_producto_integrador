// Problema 91: Primeros N caracteres de un nombre
// Capitulo 8: Cadenas de caracteres

Algoritmo Problema091
    // Variables
    Definir n, r Como Cadena;
    Definir c Como Entero;

    // Entrada
    Escribir Sin Saltar "Nombre: ";
    Leer n;
    Escribir Sin Saltar "Cantidad: ";
    Leer c;

    // Proceso
    Si c > 0 Entonces
        r <- Subcadena(n, 1, c);
    SiNo
        r <- "";
    FinSi

    // Salida
    Escribir "";
    Escribir "Respuesta: ", r;
FinAlgoritmo
