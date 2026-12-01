// Problema 017: Doble si es impar o triple si es par
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema017 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n, r;

        // Entrada
        System.out.print("Numero: ");
        n = lector.nextInt();

        // Proceso
        if (!(n % 2 == 0)) {
            r = n * 2;
        } else {
            r = n * 3;
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + r);

        lector.close();
    }
}
