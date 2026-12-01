// Problema 071: Suma de 5 numeros en un vector
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema071
    // Declaracion de variables y arreglo (base 1 en PSeInt)
    Definir i, suma, numeros Como Entero;
    Dimension numeros[5];

    // Entrada de datos
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer numeros[i];
    FinPara

    // Proceso: sumar los 5 elementos del vector
    suma <- 0;
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        suma <- suma + numeros[i];
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Suma: ", suma;
FinAlgoritmo
