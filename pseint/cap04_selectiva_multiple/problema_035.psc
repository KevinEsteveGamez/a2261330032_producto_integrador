// Problema 035: Nombre del mes y cantidad de dias (con anio bisiesto)
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema035
    // Variables
    Definir mes, anio, dias Como Entero;
    Definir nombreMes Como Caracter;

    // Entrada
    Escribir "Mes: " Sin Saltar;
    Leer mes;
    Escribir "Anio: " Sin Saltar;
    Leer anio;

    // Proceso
    dias <- 0;
    nombreMes <- "";
    Segun mes Hacer
        1:
            dias <- 31;
            nombreMes <- "ENERO";
        2:
            Si (anio MOD 4 = 0) Y ((anio MOD 100 <> 0) O (anio MOD 400 = 0)) Entonces
                dias <- 29;
            SiNo
                dias <- 28;
            FinSi
            nombreMes <- "FEBRERO";
        3:
            dias <- 31;
            nombreMes <- "MARZO";
        4:
            dias <- 30;
            nombreMes <- "ABRIL";
        5:
            dias <- 31;
            nombreMes <- "MAYO";
        6:
            dias <- 30;
            nombreMes <- "JUNIO";
        7:
            dias <- 31;
            nombreMes <- "JULIO";
        8:
            dias <- 31;
            nombreMes <- "AGOSTO";
        9:
            dias <- 30;
            nombreMes <- "SEPTIEMBRE";
        10:
            dias <- 31;
            nombreMes <- "OCTUBRE";
        11:
            dias <- 30;
            nombreMes <- "NOVIEMBRE";
        12:
            dias <- 31;
            nombreMes <- "DICIEMBRE";
    FinSegun

    // Salida
    Escribir "";
    Escribir "Mes: ", nombreMes;
    Escribir "Dias: ", dias;
FinAlgoritmo
