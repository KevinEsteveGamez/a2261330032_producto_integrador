// Problema 023: Ecuacion de primer grado
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Locale;
import java.util.Scanner;

public class Problema023 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        lector.useLocale(Locale.US);

        // Variables
        double a, b, x;

        // Entrada
        System.out.print("a: ");
        a = lector.nextDouble();
        System.out.print("b: ");
        b = lector.nextDouble();

        // Proceso
        if (a != 0.0) {
            x = -b / a;
        } else {
            x = 0.0;
        }

        // Salida
        System.out.println();
        System.out.println("x: " + x);

        lector.close();
    }
}
