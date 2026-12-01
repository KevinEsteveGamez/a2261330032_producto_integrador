// Problema 069: Cantidad de numeros primos hasta N
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema069
    // Declaracion de variables
    Definir n, cantidad, i, j, limite Como Entero;
    Definir es_primo Como Logico;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: contar primos entre 2 y n usando bandera logica
    cantidad <- 0;
    Si n >= 2 Entonces
        Para i <- 2 Hasta n Con Paso 1 Hacer
            es_primo <- Verdadero;
            limite <- trunc(i / 2);
            Si limite >= 2 Entonces
                Para j <- 2 Hasta limite Con Paso 1 Hacer
                    Si es_primo Y (i MOD j = 0) Entonces
                        es_primo <- Falso;
                    FinSi
                FinPara
            FinSi
            Si es_primo Entonces
                cantidad <- cantidad + 1;
            FinSi
        FinPara
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Cantidad: ", cantidad;
FinAlgoritmo
