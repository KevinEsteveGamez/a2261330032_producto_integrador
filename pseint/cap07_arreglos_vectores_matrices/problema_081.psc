// Problema 081: Busqueda secuencial en una matriz 4x3
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema081
    // Declaracion de variables y matriz 4x3 (base 1 en PSeInt)
    Definir num_buscar, i, j, pos1, pos2, matriz Como Entero;
    Definir encontrado Como Logico;
    Definir respuesta Como Cadena;
    Dimension matriz[4, 3];

    // Entrada de datos
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Para j <- 1 Hasta 3 Con Paso 1 Hacer
            Escribir Sin Saltar "Numero (", i - 1, ",", j - 1, "): ";
            Leer matriz[i, j];
        FinPara
    FinPara
    Escribir Sin Saltar "Numero a buscar: ";
    Leer num_buscar;

    // Proceso: busqueda secuencial reportando indices base 0 (i - 1, j - 1)
    respuesta <- "NO EXISTE";
    pos1 <- -1;
    pos2 <- -1;
    encontrado <- Falso;
    Para i <- 1 Hasta 4 Con Paso 1 Hacer
        Para j <- 1 Hasta 3 Con Paso 1 Hacer
            Si No encontrado Y matriz[i, j] = num_buscar Entonces
                respuesta <- "SI EXISTE";
                pos1 <- i - 1;
                pos2 <- j - 1;
                encontrado <- Verdadero;
            FinSi
        FinPara
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Respuesta: ", respuesta;
    Escribir "Posicion 1era Dim.: ", pos1;
    Escribir "Posicion 2da Dim.: ", pos2;
FinAlgoritmo
