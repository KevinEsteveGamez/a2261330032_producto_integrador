// Problema 012: Numero positivo, negativo o neutro
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema012 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n;
        String r = "";

        // Entrada
        System.out.print("Numero: ");
        n = lector.nextInt();

        // Proceso
        if (n > 0) {
            r = "POSITIVO";
        }
        if (n < 0) {
            r = "NEGATIVO";
        }
        if (n == 0) {
            r = "NEUTRO";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + r);

        lector.close();
    }
}
