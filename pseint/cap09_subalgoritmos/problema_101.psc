// Problema 101: Suma de vector de 5 enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

Funcion s <- Sumar(num)
    Definir i, s Como Entero;
    s <- 0;
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        s <- s + num[i];
    FinPara
FinFuncion

Algoritmo Problema101
    // Variables y Arreglo
    Definir i, s, n Como Entero;
    Dimension n[5];

    // Entrada
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer n[i];
    FinPara

    // Proceso
    s <- Sumar(n);

    // Salida
    Escribir "";
    Escribir "Suma: ", s;
FinAlgoritmo
