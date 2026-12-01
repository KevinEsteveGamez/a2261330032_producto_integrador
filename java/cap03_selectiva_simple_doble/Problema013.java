// Problema 013: Determinar si un caracter es vocal
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema013 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        char c;
        String r;

        // Entrada
        System.out.print("Caracter: ");
        c = lector.next().charAt(0);

        // Proceso
        r = "NO ES VOCAL";
        if (c == 'a' || c == 'A') {
            r = "ES VOCAL";
        }
        if (c == 'e' || c == 'E') {
            r = "ES VOCAL";
        }
        if (c == 'i' || c == 'I') {
            r = "ES VOCAL";
        }
        if (c == 'o' || c == 'O') {
            r = "ES VOCAL";
        }
        if (c == 'u' || c == 'U') {
            r = "ES VOCAL";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + r);

        lector.close();
    }
}
