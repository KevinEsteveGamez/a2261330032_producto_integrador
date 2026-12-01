// Problema 005: Radicacion de raiz n-esima de a
// Capitulo 2: Estructura secuencial

import java.util.Scanner;

public class Problema005 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        long a, r;
        int n;

        // Entrada
        System.out.print("a: ");
        a = lector.nextLong();
        System.out.print("n: ");
        n = lector.nextInt();

        // Proceso
        r = Math.round(Math.pow(a, 1.0 / n));

        // Salida
        System.out.println();
        System.out.println("Radicacion: " + r);

        lector.close();
    }
}
