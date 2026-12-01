// Problema 077: Ordenamiento burbuja de 4 numeros
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema077
    // Declaracion de variables y arreglo (base 1 en PSeInt)
    Definir temporal, i, j, limite_inf, limite_sup, numeros Como Entero;
    Dimension numeros[4];

    // Entrada de datos
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer numeros[i];
    FinPara

    // Proceso: ordenamiento por intercambio (metodo burbuja)
    limite_inf <- 1;
    limite_sup <- 4;
    Para i <- limite_inf Hasta limite_sup - 1 Con Paso 1 Hacer
        Para j <- limite_inf Hasta limite_sup - 1 Con Paso 1 Hacer
            Si numeros[j] > numeros[j + 1] Entonces
                temporal <- numeros[j];
                numeros[j] <- numeros[j + 1];
                numeros[j + 1] <- temporal;
            FinSi
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Ordenado";
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Escribir "Numero ", i, ": ", numeros[i];
    FinPara
FinAlgoritmo
