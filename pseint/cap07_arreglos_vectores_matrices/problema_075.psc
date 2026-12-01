// Problema 075: Busqueda secuencial en un vector de 7 numeros
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema075
    // Declaracion de variables y arreglo (base 1 en PSeInt)
    Definir num_buscar, posicion, i, numeros Como Entero;
    Definir encontrado Como Logico;
    Definir respuesta Como Cadena;
    Dimension numeros[7];

    // Entrada de datos
    Para i <- 1 Hasta 7 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer numeros[i];
    FinPara
    Escribir Sin Saltar "Numero a buscar: ";
    Leer num_buscar;

    // Proceso: busqueda secuencial reportando indice base 0 (i - 1)
    respuesta <- "NO EXISTE";
    posicion <- -1;
    encontrado <- Falso;
    Para i <- 1 Hasta 7 Con Paso 1 Hacer
        Si No encontrado Y numeros[i] = num_buscar Entonces
            respuesta <- "EXISTE";
            posicion <- i - 1;
            encontrado <- Verdadero;
        FinSi
    FinPara

    // Salida de resultados
    Escribir "";
    Escribir "Respuesta: ", respuesta;
    Escribir "Posicion: ", posicion;
FinAlgoritmo
