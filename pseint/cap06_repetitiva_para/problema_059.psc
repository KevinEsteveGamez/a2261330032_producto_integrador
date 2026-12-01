// Problema 059: Cantidad de multiplos de 5 hasta N (Para)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema059
    // Declaracion de variables
    Definir i, cantidad, n Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: recorrer los multiplos de 5 hasta n con paso 5
    cantidad <- 0;
    Si n >= 5 Entonces
        Para i <- 5 Hasta n Con Paso 5 Hacer
            cantidad <- cantidad + 1;
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
