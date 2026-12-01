// Problema 072: Numero mayor en un vector de 5 elementos
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema072
    // Declaracion de variables y arreglo (base 1 en PSeInt)
    Definir i, mayor, numeros Como Entero;
    Dimension numeros[5];

    // Entrada de datos
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer numeros[i];
    FinPara

    // Proceso: inicializar mayor con el primer elemento y buscar el maximo
    mayor <- numeros[1];
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        Si numeros[i] > mayor Entonces
            mayor <- numeros[i];
        FinSi
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Mayor: ", mayor;
FinAlgoritmo
