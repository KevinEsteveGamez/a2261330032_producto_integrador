// Problema 99: Cantidad de digitos con funcion CantidadDigitos
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

Funcion c <- CantidadDigitos(num)
    Definir c, copia Como Entero;
    copia <- num;
    c <- 0;
    Mientras copia > 0 Hacer
        copia <- trunc(copia / 10);
        c <- c + 1;
    FinMientras
FinFuncion

Algoritmo Problema099
    // Variables
    Definir n, c Como Entero;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso
    c <- CantidadDigitos(n);

    // Salida
    Escribir "";
    Escribir "Cant. Digitos: ", c;
FinAlgoritmo
