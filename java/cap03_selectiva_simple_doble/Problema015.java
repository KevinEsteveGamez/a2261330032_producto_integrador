// Problema 015: Numero par o impar
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema015 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n;
        String r;

        // Entrada
        System.out.print("Numero: ");
        n = lector.nextInt();

        // Proceso
        if (n % 2 == 0) {
            r = "PAR";
        } else {
            r = "IMPAR";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + r);

        lector.close();
    }
}
