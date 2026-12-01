// Problema 036: Precio por calidad y producto
// Capitulo 4: Estructura selectiva multiple

Algoritmo Problema036
    // Variables
    Definir calidad, producto, precio Como Entero;

    // Entrada
    Escribir "Calidad: " Sin Saltar;
    Leer calidad;
    Escribir "Producto: " Sin Saltar;
    Leer producto;

    // Proceso
    precio <- 0;
    Segun calidad Hacer
        1:
            Segun producto Hacer
                1:
                    precio <- 5000;
                2:
                    precio <- 4500;
                3:
                    precio <- 4000;
            FinSegun
        2:
            Segun producto Hacer
                1:
                    precio <- 4500;
                2:
                    precio <- 4000;
                3:
                    precio <- 3500;
            FinSegun
        3:
            Segun producto Hacer
                1:
                    precio <- 4000;
                2:
                    precio <- 3500;
                3:
                    precio <- 3000;
            FinSegun
    FinSegun

    // Salida
    Escribir "";
    Escribir "Precio: ", precio;
FinAlgoritmo
