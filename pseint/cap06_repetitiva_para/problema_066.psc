// Problema 066: Multiplos de M en un rango
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema066
    // Declaracion de variables
    Definir num_inicial, num_final, num_multiplo, cantidad, i Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Num. Inicial: ";
    Leer num_inicial;
    Escribir Sin Saltar "Num. Final: ";
    Leer num_final;
    Escribir Sin Saltar "Num. Multiplo: ";
    Leer num_multiplo;

    // Proceso: contar cuantos numeros en el rango son multiplos de num_multiplo
    cantidad <- 0;
    Si num_multiplo <> 0 Y num_inicial <= num_final Entonces
        Para i <- num_inicial Hasta num_final Con Paso 1 Hacer
            Si i MOD num_multiplo = 0 Entonces
                cantidad <- cantidad + 1;
            FinSi
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
