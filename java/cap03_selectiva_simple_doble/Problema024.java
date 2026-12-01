// Problema 024: Ecuacion de segundo grado (raices reales)
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Locale;
import java.util.Scanner;

public class Problema024 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        lector.useLocale(Locale.US);

        // Variables
        double a, b, c, d, x1, x2;

        // Entrada
        System.out.print("a: ");
        a = lector.nextDouble();
        System.out.print("b: ");
        b = lector.nextDouble();
        System.out.print("c: ");
        c = lector.nextDouble();

        // Proceso
        d = Math.pow(b, 2) - 4.0 * a * c;
        if (a != 0.0 && d >= 0.0) {
            x1 = (-b + Math.sqrt(d)) / (2.0 * a);
            x2 = (-b - Math.sqrt(d)) / (2.0 * a);
        } else {
            x1 = 0.0;
            x2 = 0.0;
        }

        // Salida
        System.out.println();
        System.out.println("x1: " + x1);
        System.out.println("x2: " + x2);

        lector.close();
    }
}
