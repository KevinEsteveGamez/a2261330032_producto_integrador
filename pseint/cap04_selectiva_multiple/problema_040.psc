// Problema 040: Conversion a numeros romanos (< 4000)
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema040
    // Variables
    Definir num, unidades, decenas, centenas, millares Como Entero;
    Definir romano Como Caracter;

    // Entrada
    Escribir "Numero: " Sin Saltar;
    Leer num;

    // Proceso
    romano <- "";
    Si num > 0 Y num <= 3999 Entonces
        unidades <- num MOD 10;
        num <- trunc(num / 10);
        decenas <- num MOD 10;
        num <- trunc(num / 10);
        centenas <- num MOD 10;
        num <- trunc(num / 10);
        millares <- num MOD 10;

        Segun millares Hacer
            1:
                romano <- Concatenar(romano, "M");
            2:
                romano <- Concatenar(romano, "MM");
            3:
                romano <- Concatenar(romano, "MMM");
        FinSegun

        Segun centenas Hacer
            1:
                romano <- Concatenar(romano, "C");
            2:
                romano <- Concatenar(romano, "CC");
            3:
                romano <- Concatenar(romano, "CCC");
            4:
                romano <- Concatenar(romano, "CD");
            5:
                romano <- Concatenar(romano, "D");
            6:
                romano <- Concatenar(romano, "DC");
            7:
                romano <- Concatenar(romano, "DCC");
            8:
                romano <- Concatenar(romano, "DCCC");
            9:
                romano <- Concatenar(romano, "CM");
        FinSegun

        Segun decenas Hacer
            1:
                romano <- Concatenar(romano, "X");
            2:
                romano <- Concatenar(romano, "XX");
            3:
                romano <- Concatenar(romano, "XXX");
            4:
                romano <- Concatenar(romano, "XL");
            5:
                romano <- Concatenar(romano, "L");
            6:
                romano <- Concatenar(romano, "LX");
            7:
                romano <- Concatenar(romano, "LXX");
            8:
                romano <- Concatenar(romano, "LXXX");
            9:
                romano <- Concatenar(romano, "XC");
        FinSegun

        Segun unidades Hacer
            1:
                romano <- Concatenar(romano, "I");
            2:
                romano <- Concatenar(romano, "II");
            3:
                romano <- Concatenar(romano, "III");
            4:
                romano <- Concatenar(romano, "IV");
            5:
                romano <- Concatenar(romano, "V");
            6:
                romano <- Concatenar(romano, "VI");
            7:
                romano <- Concatenar(romano, "VII");
            8:
                romano <- Concatenar(romano, "VIII");
            9:
                romano <- Concatenar(romano, "IX");
        FinSegun
    FinSi

    // Salida
    Escribir "";
    Escribir "Romano: ", romano;
FinAlgoritmo
