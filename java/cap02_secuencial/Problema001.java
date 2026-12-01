// Problema 001: Suma de dos numeros enteros
// Capitulo 2: Estructura secuencial

import java.util.Scanner;

public class Problema001 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n1, n2, s;

        // Entrada
        System.out.print("Numero 1: ");
        n1 = lector.nextInt();
        System.out.print("Numero 2: ");
        n2 = lector.nextInt();

        // Proceso
        s = n1 + n2;

        // Salida
        System.out.println();
        System.out.println("Suma: " + s);

        lector.close();
    }
}
