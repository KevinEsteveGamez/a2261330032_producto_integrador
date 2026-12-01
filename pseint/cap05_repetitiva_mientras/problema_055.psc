// Problema 055: Conversion de base 10 a otra base menor que 10
// Capitulo 5: Estructura repetitiva Mientras

Algoritmo Problema055
    // Variables
    Definir num, base, digito, resultado, factor Como Entero;

    // Entrada
    Escribir "Numero Base 10: " Sin Saltar;
    Leer num;
    Escribir "Convertir a base: " Sin Saltar;
    Leer base;

    // Proceso (conversion por divisiones sucesivas con factor posicional)
    resultado <- 0;
    factor <- 1;
    Mientras num > 0 Hacer
        digito <- num MOD base;
        num <- trunc(num / base);
        resultado <- resultado + digito * factor;
        factor <- factor * 10;
    FinMientras

    // Salida
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
