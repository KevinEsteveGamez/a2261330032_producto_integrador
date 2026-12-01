// Problema 056: Suma de los primeros N numeros naturales (Para)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema056
    // Declaracion de variables
    Definir i, n, suma Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: acumular la suma de 1 hasta n usando Para
    suma <- 0;
    Si n >= 1 Entonces
        Para i <- 1 Hasta n Con Paso 1 Hacer
            suma <- suma + i;
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Suma: ", suma;
FinAlgoritmo
