// Problema 90: Clasificar caracter (letra, numero o simbolo)
// Capitulo 8: Cadenas de caracteres

// Funcion auxiliar para obtener el codigo ASCII imprimible (32..126)
Funcion cod <- CodigoASCII(car)
    Definir cod, i Como Entero;
    Definir tabla1, tabla2, tabla3 Como Cadena;
    Definir encontrado Como Logico;

    cod <- 0;
    encontrado <- Falso;

    // Comilla doble (34) entre '!' (33) y '#' (35)
    Si car > "!" Y car < "#" Entonces
        cod <- 34;
        encontrado <- Verdadero;
    SiNo
        // Comilla simple (39) entre '&' (38) y '(' (40)
        Si car > "&" Y car < "(" Entonces
            cod <- 39;
            encontrado <- Verdadero;
        FinSi
    FinSi

    // Caracteres 32..33 (' ' y '!')
    Si No encontrado Entonces
        tabla1 <- " !";
        i <- 1;
        Mientras i <= Longitud(tabla1) Y No encontrado Hacer
            Si Subcadena(tabla1, i, i) = car Entonces
                cod <- 31 + i;
                encontrado <- Verdadero;
            FinSi
            i <- i + 1;
        FinMientras
    FinSi

    // Caracteres 35..38 ('#', '$', '%', '&')
    Si No encontrado Entonces
        tabla2 <- "#$%&";
        i <- 1;
        Mientras i <= Longitud(tabla2) Y No encontrado Hacer
            Si Subcadena(tabla2, i, i) = car Entonces
                cod <- 34 + i;
                encontrado <- Verdadero;
            FinSi
            i <- i + 1;
        FinMientras
    FinSi

    // Caracteres 40..126 ('(' .. '~')
    Si No encontrado Entonces
        tabla3 <- "()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_`abcdefghijklmnopqrstuvwxyz{|}~";
        i <- 1;
        Mientras i <= Longitud(tabla3) Y No encontrado Hacer
            Si Subcadena(tabla3, i, i) = car Entonces
                cod <- 39 + i;
                encontrado <- Verdadero;
            FinSi
            i <- i + 1;
        FinMientras
    FinSi
FinFuncion

Algoritmo Problema090
    // Variables
    Definir c Como Caracter;
    Definir r Como Cadena;
    Definir a Como Entero;

    // Entrada
    Escribir Sin Saltar "Caracter: ";
    Leer c;

    // Proceso
    a <- CodigoASCII(Mayusculas(Subcadena(c, 1, 1)));
    Si a >= 48 Y a <= 57 Entonces
        r <- "ES NUMERO";
    SiNo
        Si a >= 65 Y a <= 90 Entonces
            r <- "ES LETRA";
        SiNo
            r <- "ES SIMBOLO";
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", r;
FinAlgoritmo
