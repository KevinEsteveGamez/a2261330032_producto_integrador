// Problema 064: Suma de serie de fracciones i/(i+1)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema064
    // Declaracion de variables
    Definir i, n Como Entero;
    Definir suma Como Real;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: acumular la serie 1/2 + 2/3 + ... + (n-1)/n
    suma <- 0;
    Si n - 1 >= 1 Entonces
        Para i <- 1 Hasta n - 1 Con Paso 1 Hacer
            suma <- suma + (i / (i + 1));
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Suma: ", suma;
FinAlgoritmo
