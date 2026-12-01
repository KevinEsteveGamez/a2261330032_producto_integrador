// Problema 038: Validacion de una fecha (con anios bisiestos)
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema038
    // Variables
    Definir dia, mes, anio, diaMax Como Entero;
    Definir respuesta Como Caracter;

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

    Si (dia > 0 Y dia <= diaMax) Y (mes > 0 Y mes < 13) Y (anio > 0) Entonces
        respuesta <- "CORRECTO";
    SiNo
        respuesta <- "INCORRECTO";
    FinSi

    // Salida
    Escribir "";
    Escribir "Respuesta: ", respuesta;
FinAlgoritmo
