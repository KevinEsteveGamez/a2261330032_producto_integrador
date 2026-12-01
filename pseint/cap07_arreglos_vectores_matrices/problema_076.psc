// Problema 076: Elementos comunes entre dos vectores A y B
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema076
    // Declaracion de variables y arreglos (base 1 en PSeInt)
    Definir cantidad, i, j, arreglo_a, arreglo_b Como Entero;
    Dimension arreglo_a[4], arreglo_b[4];

    // Entrada de datos del arreglo A
    Escribir "Arreglo A";
    Escribir "==========";
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer arreglo_a[i];
    FinPara

    // Entrada de datos del arreglo B
    Escribir "";
    Escribir "Arreglo B";
    Escribir "==========";
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer arreglo_b[i];
    FinPara

    // Proceso: contar coincidencias de elementos de A presentes en B
    cantidad <- 0;
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Para j <- 1 Hasta 4 Con Paso 1 Hacer
            Si arreglo_a[i] = arreglo_b[j] Entonces
                cantidad <- cantidad + 1;
            FinSi
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
