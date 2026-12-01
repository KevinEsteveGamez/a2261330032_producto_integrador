// Problema 074: Cantidad de numeros primos en un vector
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema074
    // Declaracion de variables y arreglo (base 1 en PSeInt)
    Definir cantidad, i, j, limite, numeros Como Entero;
    Definir es_primo Como Logico;
    Dimension numeros[5];

    // Entrada de datos
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer numeros[i];
    FinPara

    // Proceso: contar cuantos elementos del vector son primos (validando >= 2)
    cantidad <- 0;
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        Si numeros[i] < 2 Entonces
            es_primo <- Falso;
        SiNo
            es_primo <- Verdadero;
            limite <- trunc(numeros[i] / 2);
            Si limite >= 2 Entonces
                Para j <- 2 Hasta limite Con Paso 1 Hacer
                    Si es_primo Y (numeros[i] MOD j = 0) Entonces
                        es_primo <- Falso;
                    FinSi
                FinPara
            FinSi
        FinSi
        Si es_primo Entonces
            cantidad <- cantidad + 1;
        FinSi
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
