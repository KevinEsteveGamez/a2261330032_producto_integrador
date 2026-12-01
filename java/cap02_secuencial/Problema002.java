// Problema 002: Cociente y residuo de dos numeros enteros
// Capitulo 2: Estructura secuencial

import java.util.Scanner;

public class Problema002 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n1, n2, c, r;

        // Entrada
        System.out.print("Numero 1: ");
        n1 = lector.nextInt();
        System.out.print("Numero 2: ");
        n2 = lector.nextInt();

        // Proceso
        c = n1 / n2;
        r = n1 % n2;

        // Salida
        System.out.println();
        System.out.println("Cociente: " + c);
        System.out.println("Residuo: " + r);

        lector.close();
    }
}
