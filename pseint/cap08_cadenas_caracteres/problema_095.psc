// Problema 95: Reemplazar espacios en blanco por asteriscos
// Capitulo 8: Cadenas de caracteres

Algoritmo Problema095
    // Variables
    Definir f1, f2, c Como Cadena;
    Definir i Como Entero;

    // Entrada
    Escribir Sin Saltar "Frase: ";
    Leer f1;

    // Proceso
    f2 <- "";
    Para i <- 1 Hasta Longitud(f1) Con Paso 1 Hacer
        c <- Subcadena(f1, i, i);
        Si c = " " Entonces
            c <- "*";
        FinSi
        f2 <- Concatenar(f2, c);
    FinPara

    // Salida
    Escribir "";
    Escribir "Frase encriptada: ", f2;
FinAlgoritmo
