// Problema 009: Area de un circulo
// Capitulo 2: Estructura secuencial

import java.util.Locale;
import java.util.Scanner;

public class Problema009 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        lector.useLocale(Locale.US);

        // Constantes
        final double PI = 3.14159;

        // Variables
        double r, a;

        // Entrada
        System.out.print("Radio: ");
        r = lector.nextDouble();

        // Proceso
        a = PI * Math.pow(r, 2);

        // Salida
        System.out.println();
        System.out.println("Area: " + a);

        lector.close();
    }
}
