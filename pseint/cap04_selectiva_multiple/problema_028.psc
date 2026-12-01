// Problema 028: Calculadora aritmetica basica (+, -, *, /)
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema028
    // Variables
    Definir operacion Como Caracter;
    Definir num1, num2, resultado Como Entero;

    // Entrada
    Escribir "Operacion: " Sin Saltar;
    Leer operacion;
    Escribir "Numero 1: " Sin Saltar;
    Leer num1;
    Escribir "Numero 2: " Sin Saltar;
    Leer num2;

    // Proceso (en PSeInt Segun solo acepta enteros, se usa Si/SiNo encadenado)
    resultado <- 0;
    Si operacion = "+" Entonces
        resultado <- num1 + num2;
    SiNo
        Si operacion = "-" Entonces
            resultado <- num1 - num2;
        SiNo
            Si operacion = "*" Entonces
                resultado <- num1 * num2;
            SiNo
                Si operacion = "/" Entonces
                    Si num2 <> 0 Entonces
                        resultado <- trunc(num1 / num2);
                    SiNo
                        resultado <- 0;
                    FinSi
                FinSi
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
