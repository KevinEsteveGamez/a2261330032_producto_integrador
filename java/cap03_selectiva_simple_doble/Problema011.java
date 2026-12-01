// Problema 011: Mayor de dos numeros enteros
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema011 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n1, n2, m = 0;

        // Entrada
        System.out.print("Numero 1: ");
        n1 = lector.nextInt();
        System.out.print("Numero 2: ");
        n2 = lector.nextInt();

        // Proceso
        if (n1 > n2) {
            m = n1;
        }
        if (n2 > n1) {
            m = n2;
        }

        // Salida
        System.out.println();
        System.out.println("Mayor: " + m);

        lector.close();
    }
}
