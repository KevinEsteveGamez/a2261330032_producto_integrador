// Problema 016: Mayor de tres numeros enteros
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema016 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n1, n2, n3, m;

        // Entrada
        System.out.print("Numero 1: ");
        n1 = lector.nextInt();
        System.out.print("Numero 2: ");
        n2 = lector.nextInt();
        System.out.print("Numero 3: ");
        n3 = lector.nextInt();

        // Proceso
        if (n1 > n2) {
            if (n1 > n3) {
                m = n1;
            } else {
                m = n3;
            }
        } else {
            if (n2 > n3) {
                m = n2;
            } else {
                m = n3;
            }
        }

        // Salida
        System.out.println();
        System.out.println("Mayor: " + m);

        lector.close();
    }
}
