// Problema 029: Determinar si una letra es vocal (selectiva multiple)
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema029
    // Variables
    Definir letra, resultado Como Caracter;

    // Entrada
    Escribir "Letra: " Sin Saltar;
    Leer letra;

    // Proceso
    Si letra = "a" O letra = "A" Entonces
        resultado <- "ES VOCAL";
    SiNo
        Si letra = "e" O letra = "E" Entonces
            resultado <- "ES VOCAL";
        SiNo
            Si letra = "i" O letra = "I" Entonces
                resultado <- "ES VOCAL";
            SiNo
                Si letra = "o" O letra = "O" Entonces
                    resultado <- "ES VOCAL";
                SiNo
                    Si letra = "u" O letra = "U" Entonces
                        resultado <- "ES VOCAL";
                    SiNo
                        resultado <- "NO ES VOCAL";
                    FinSi
                FinSi
            FinSi
        FinSi
    FinSi

    // Salida
    Escribir "";
    Escribir "Resultado: ", resultado;
FinAlgoritmo
