// Problema 065: Cantidad de positivos y negativos en un rango
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema065
    // Declaracion de variables
    Definir num_inicial, num_final, cant_positivo, cant_negativo, i Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Num. Inicial: ";
    Leer num_inicial;
    Escribir Sin Saltar "Num. Final: ";
    Leer num_final;

    // Proceso: contar positivos y negativos en el rango excluyendo 0
    cant_positivo <- 0;
    cant_negativo <- 0;
    Si num_inicial <= num_final Entonces
        Para i <- num_inicial Hasta num_final Con Paso 1 Hacer
            Si i <> 0 Entonces
                Si i < 0 Entonces
                    cant_negativo <- cant_negativo + 1;
                SiNo
                    cant_positivo <- cant_positivo + 1;
                FinSi
            FinSi
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cant. Positivo: ", cant_positivo;
    Escribir "Cant. Negativo: ", cant_negativo;
FinAlgoritmo
