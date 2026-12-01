// Problema 98: Par o impar con procedimiento ParImpar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

SubProceso ParImpar(num, res Por Referencia)
    Si num MOD 2 = 0 Entonces
        res <- "PAR";
    SiNo
        res <- "IMPAR";
    FinSi
FinSubProceso

Algoritmo Problema098
    // Variables
    Definir n Como Entero;
    Definir r Como Cadena;

    // Entrada
    Escribir Sin Saltar "Numero: ";
    Leer n;

    // Proceso
    r <- "";
    ParImpar(n, r);

    // Salida
    Escribir "";
    Escribir "Resultado: ", r;
FinAlgoritmo
