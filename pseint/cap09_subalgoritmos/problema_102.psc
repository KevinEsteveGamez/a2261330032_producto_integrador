// Problema 102: Ordenar vector de 4 enteros con procedimiento Ordenar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

SubProceso Ordenar(num Por Referencia)
    Definir tmp, i, j, li, ls Como Entero;
    li <- 1;
    ls <- 4;
    Para i <- li Hasta ls - 1 Con Paso 1 Hacer
        Para j <- li Hasta ls - 1 Con Paso 1 Hacer
            Si num[j] > num[j + 1] Entonces
                tmp <- num[j];
                num[j] <- num[j + 1];
                num[j + 1] <- tmp;
            FinSi
        FinPara
    FinPara
FinSubProceso

Algoritmo Problema102
    // Variables y Arreglo
    Definir i, n Como Entero;
    Dimension n[4];

    // Entrada
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer n[i];
    FinPara

    // Proceso
    Ordenar(n);

    // Salida
    Escribir "";
    Escribir "Ordenado";
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Escribir "Numero ", i, ": ", n[i];
    FinPara
FinAlgoritmo
