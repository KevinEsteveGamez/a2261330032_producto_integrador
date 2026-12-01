// Problema 008: Interes compuesto
// Capitulo 2: Estructura secuencial

import java.util.Locale;
import java.util.Scanner;

public class Problema008 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        lector.useLocale(Locale.US);

        // Variables
        double c, r, t, i, m;

        // Entrada
        System.out.print("Capital: ");
        c = lector.nextDouble();
        System.out.print("Tasa de interes: ");
        r = lector.nextDouble();
        System.out.print("Tiempo: ");
        t = lector.nextDouble();

        // Proceso
        m = Math.pow(1.0 + r / 100.0, t) * c;
        i = m - c;

        // Salida
        System.out.println();
        System.out.println("Interes: " + String.format(Locale.US, "%.3f", i));
        System.out.println("Monto: " + String.format(Locale.US, "%.3f", m));

        lector.close();
    }
}
