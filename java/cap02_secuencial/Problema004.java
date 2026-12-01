// Problema 004: Potencia de a elevado a n
// Capitulo 2: Estructura secuencial

import java.util.Scanner;

public class Problema004 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int a, n;
        long p;

        // Entrada
        System.out.print("a: ");
        a = lector.nextInt();
        System.out.print("n: ");
        n = lector.nextInt();

        // Proceso
        p = Math.round(Math.pow(a, n));

        // Salida
        System.out.println();
        System.out.println("Potencia: " + p);

        lector.close();
    }
}
