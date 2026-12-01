// Problema 057: Cantidad de enteros en un rango (Para)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema057
    // Declaracion de variables
    Definir i, cantidad, num_inicial, num_final, limite_inicial, limite_final Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Num. Inicial: ";
    Leer num_inicial;
    Escribir Sin Saltar "Num. Final: ";
    Leer num_final;

    // Proceso: contar enteros estrictamente entre num_inicial y num_final
    cantidad <- 0;
    limite_inicial <- num_inicial + 1;
    limite_final <- num_final - 1;
    Si limite_inicial <= limite_final Entonces
        Para i <- limite_inicial Hasta limite_final Con Paso 1 Hacer
            cantidad <- cantidad + 1;
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
