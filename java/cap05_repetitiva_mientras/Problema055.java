// Problema 055: Conversion de base 10 a otra base menor que 10
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema055 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero Base 10: ");
        long numero = lector.nextLong();
        System.out.print("Convertir a base: ");
        long base = lector.nextLong();

        // Proceso
        long resultado = 0;
        long factor = 1;
        while (numero > 0) {
            long digito = numero % base;
            numero = numero / base;
            resultado = resultado + digito * factor;
            factor = factor * 10;
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + resultado);
        lector.close();
    }
}
