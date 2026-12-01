// Problema 94: Frase sin espacios en blanco
// Capitulo 8: Cadenas de caracteres

Algoritmo Problema094
    // Variables
    Definir f1, f2, t Como Cadena;
    Definir i, p Como Entero;

    // Entrada
    Escribir Sin Saltar "Frase: ";
    Leer f1;

    // Proceso
    p <- 1;
    f2 <- "";
    Para i <- 1 Hasta Longitud(f1) Con Paso 1 Hacer
        Si Subcadena(f1, i, i) = " " Entonces
            Si i > p Entonces
                t <- Subcadena(f1, p, i - 1);
                f2 <- Concatenar(f2, t);
            FinSi
            p <- i + 1;
        FinSi
    FinPara
    Si p <= Longitud(f1) Entonces
        t <- Subcadena(f1, p, Longitud(f1));
        f2 <- Concatenar(f2, t);
    FinSi

    // Salida
    Escribir "";
    Escribir "Frase sin espacios: ", f2;
FinAlgoritmo
