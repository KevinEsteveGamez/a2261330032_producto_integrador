// Problema 93: Contar repeticiones de una letra en una frase
// Capitulo 8: Cadenas de caracteres

Algoritmo Problema093
    // Variables
    Definir f, l, letraMayus Como Cadena;
    Definir c, i Como Entero;

    // Entrada
    Escribir Sin Saltar "Frase: ";
    Leer f;
    Escribir Sin Saltar "Letra: ";
    Leer l;

    // Proceso
    letraMayus <- Mayusculas(Subcadena(l, 1, 1));
    c <- 0;
    Para i <- 1 Hasta Longitud(f) Con Paso 1 Hacer
        Si Mayusculas(Subcadena(f, i, i)) = letraMayus Entonces
            c <- c + 1;
        FinSi
    FinPara

    // Salida
    Escribir "";
    Escribir "Cantidad: ", c;
FinAlgoritmo
