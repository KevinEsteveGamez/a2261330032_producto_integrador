// Problema 068: Determinar si un numero es primo (Para)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema068
    // Declaracion de variables
    Definir n, i, limite Como Entero;
    Definir es_primo Como Logico;
    Definir respuesta Como Cadena;

    // Entrada de datos
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso: verificar divisibilidad entre 2 y trunc(n / 2) usando bandera
    Si n < 2 Entonces
        es_primo <- Falso;
    SiNo
        es_primo <- Verdadero;
        limite <- trunc(n / 2);
        Si limite >= 2 Entonces
            Para i <- 2 Hasta limite Con Paso 1 Hacer
                Si es_primo Y (n MOD i = 0) Entonces
                    es_primo <- Falso;
                FinSi
            FinPara
        FinSi
    FinSi

    Si es_primo Entonces
        respuesta <- "ES PRIMO";
    SiNo
        respuesta <- "NO ES PRIMO";
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Respuesta: ", respuesta;
FinAlgoritmo
