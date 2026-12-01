// Problema 073: Multiplos de un divisor en un vector de 5 numeros
// Capitulo 7: Arreglos (vectores y matrices)
Algoritmo Problema073
    // Declaracion de variables y arreglo (base 1 en PSeInt)
    Definir divisor, i, cantidad, numeros Como Entero;
    Dimension numeros[5];

    // Entrada de datos
    Para i <- 1 Hasta 5 Con Paso 1 Hacer
        Escribir Sin Saltar "Numero ", i, ": ";
        Leer numeros[i];
    FinPara
    Escribir Sin Saltar "Divisor: ";
    Leer divisor;

    // Proceso: contar cuantos elementos son multiplos del divisor
    cantidad <- 0;
    Si divisor <> 0 Entonces
        Para i <- 1 Hasta 5 Con Paso 1 Hacer
            Si numeros[i] MOD divisor = 0 Entonces
                cantidad <- cantidad + 1;
            FinSi
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
