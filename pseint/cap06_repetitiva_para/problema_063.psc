// Problema 063: Numeros amigos (Para)
// Capitulo 6: Estructura repetitiva Para
Algoritmo Problema063
    // Declaracion de variables
    Definir i, n1, n2, s1, s2, lim1, lim2 Como Entero;
    Definir resultado Como Cadena;

    // Entrada de datos
    Escribir Sin Saltar "Numero 1: ";
    Leer n1;
    Escribir Sin Saltar "Numero 2: ";
    Leer n2;

    // Proceso: calcular la suma de divisores propios de cada numero
    s1 <- 0;
    s2 <- 0;
    lim1 <- trunc(n1 / 2);
    lim2 <- trunc(n2 / 2);

    Si lim1 >= 1 Entonces
        Para i <- 1 Hasta lim1 Con Paso 1 Hacer
            Si n1 MOD i = 0 Entonces
                s1 <- s1 + i;
            FinSi
        FinPara
    FinSi

    Si lim2 >= 1 Entonces
        Para i <- 1 Hasta lim2 Con Paso 1 Hacer
            Si n2 MOD i = 0 Entonces
                s2 <- s2 + i;
            FinSi
        FinPara
    FinSi

    Si n1 = s2 Y n2 = s1 Entonces
        resultado <- "SON AMIGOS";
    SiNo
        resultado <- "NO SON AMIGOS";
    FinSi

    // Salida de resultados
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
