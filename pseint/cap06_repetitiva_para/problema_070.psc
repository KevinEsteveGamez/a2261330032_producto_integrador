// Problema 070: Multiplo antecesor de un numero
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema070
    // Declaracion de variables
    Definir n, divisor, i, respuesta Como Entero;
    Definir encontrado Como Logico;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;
    Escribir Sin Saltar "Divisor: ";
    Leer divisor;

    // Proceso: buscar el mayor multiplo antecesor recorriendo de n-1 hasta 1
    respuesta <- 0;
    encontrado <- Falso;
    Si divisor <> 0 Y n - 1 >= 1 Entonces
        Para i <- n - 1 Hasta 1 Con Paso -1 Hacer
            Si No encontrado Y (i MOD divisor = 0) Entonces
                respuesta <- i;
                encontrado <- Verdadero;
            FinSi
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Respuesta: ", respuesta;
FinAlgoritmo
