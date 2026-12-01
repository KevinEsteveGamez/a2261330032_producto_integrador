// Problema 034: Importe de examen de admision
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema034
    // Variables
    Definir colegio, nivel Como Caracter;
    Definir montoPagar Como Entero;

    // Entrada
    Escribir "Colegio: " Sin Saltar;
    Leer colegio;
    Escribir "Nivel: " Sin Saltar;
    Leer nivel;

    // Proceso (en PSeInt Segun solo acepta enteros, se usa Si/SiNo anidado)
    montoPagar <- 0;
    Si colegio = "N" O colegio = "n" Entonces
        Si nivel = "A" O nivel = "a" Entonces
            montoPagar <- 300;
        SiNo
            Si nivel = "B" O nivel = "b" Entonces
                montoPagar <- 200;
            SiNo
                Si nivel = "C" O nivel = "c" Entonces
                    montoPagar <- 100;
                FinSi
            FinSi
        FinSi
    SiNo
        Si colegio = "P" O colegio = "p" Entonces
            Si nivel = "A" O nivel = "a" Entonces
                montoPagar <- 400;
            SiNo
                Si nivel = "B" O nivel = "b" Entonces
                    montoPagar <- 300;
                SiNo
                    Si nivel = "C" O nivel = "c" Entonces
                        montoPagar <- 200;
                    FinSi
                FinSi
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Monto a pagar: ", montoPagar;
FinAlgoritmo
