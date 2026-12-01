// Problema 058: Cantidad de pares en un rango (Para)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema058
    // Declaracion de variables
    Definir i, cant_pares, num_inicial, num_final, limite_inicial, limite_final Como Entero;

    // Entrada de datos
    Escribir Sin Saltar "Num. Inicial: ";
    Leer num_inicial;
    Escribir Sin Saltar "Num. Final: ";
    Leer num_final;

    // Proceso: contar numeros pares estrictamente entre num_inicial y num_final
    cant_pares <- 0;
    limite_inicial <- num_inicial + 1;
    limite_final <- num_final - 1;
    Si limite_inicial <= limite_final Entonces
        Para i <- limite_inicial Hasta limite_final Con Paso 1 Hacer
            Si i MOD 2 = 0 Entonces
                cant_pares <- cant_pares + 1;
            FinSi
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cant. Pares: ", cant_pares;
FinAlgoritmo
