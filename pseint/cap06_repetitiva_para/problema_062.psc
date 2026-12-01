// Problema 062: Determinar si un numero es perfecto
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema062
    // Declaracion de variables
    Definir n, suma_divisores, i, limite Como Entero;
    Definir resultado Como Cadena;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: sumar los divisores propios de n
    suma_divisores <- 0;
    limite <- trunc(n / 2);
    Si limite >= 1 Entonces
        Para i <- 1 Hasta limite Con Paso 1 Hacer
            Si n MOD i = 0 Entonces
                suma_divisores <- suma_divisores + i;
            FinSi
        FinPara
    FinSi

    Si n > 0 Y n = suma_divisores Entonces
        resultado <- "PERFECTO";
    SiNo
        resultado <- "NO ES PERFECTO";
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
