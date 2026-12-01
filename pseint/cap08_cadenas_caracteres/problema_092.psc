// Problema 92: Generar codigo a partir de un nombre
// Capitulo 8: Cadenas de caracteres

Algoritmo Problema092
    // Variables
    Definir p, t, u, l, n, c Como Cadena;

    // Entrada
    Escribir Sin Saltar "Nombre: ";
    Leer n;

    // Proceso
    p <- Subcadena(n, 1, 1);
    t <- Subcadena(n, 3, 3);
    u <- Subcadena(n, Longitud(n), Longitud(n));
    l <- ConvertirATexto(Longitud(n));
    c <- Concatenar(Concatenar(Concatenar(p, t), u), l);

    // Salida
    Escribir "";
    Escribir "Codigo: ", c;
FinAlgoritmo
