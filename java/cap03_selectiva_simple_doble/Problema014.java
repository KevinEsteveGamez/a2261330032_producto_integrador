// Problema 014: Multiplo de 3 y 5
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema014 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n;
        String r;

        // Entrada
        System.out.print("Numero: ");
        n = lector.nextInt();

        // Proceso
        if (n % 3 == 0 && n % 5 == 0) {
            r = "SI ES MULTIPLO DE 3 Y 5";
        } else {
            r = "NO ES MULTIPLO DE 3 Y 5";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + r);

        lector.close();
    }
}
