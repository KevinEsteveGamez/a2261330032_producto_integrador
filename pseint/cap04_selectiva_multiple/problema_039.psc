// Problema 039: Fecha del dia siguiente
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema039
    // Variables
    Definir dia, mes, anio, diaMax Como Entero;

    // Entrada
    Escribir "Dia: " Sin Saltar;
    Leer dia;
    Escribir "Mes: " Sin Saltar;
    Leer mes;
    Escribir "Anio: " Sin Saltar;
    Leer anio;

    // Proceso
    diaMax <- 0;
    Segun mes Hacer
        1, 3, 5, 7, 8, 10, 12:
            diaMax <- 31;
        4, 6, 9, 11:
            diaMax <- 30;
        2:
            Si (anio MOD 4 = 0) Y ((anio MOD 100 <> 0) O (anio MOD 400 = 0)) Entonces
                diaMax <- 29;
            SiNo
                diaMax <- 28;
            FinSi
    FinSegun

    dia <- dia + 1;
    Si dia > diaMax Entonces
        dia <- 1;
        mes <- mes + 1;
        Si mes = 13 Entonces
            mes <- 1;
            anio <- anio + 1;
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Dia: ", dia;
    Escribir "Mes: ", mes;
    Escribir "Anio: ", anio;
FinAlgoritmo
