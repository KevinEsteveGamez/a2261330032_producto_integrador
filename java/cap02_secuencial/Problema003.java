// Problema 003: IGV y precio de venta
// Capitulo 2: Estructura secuencial

import java.util.Locale;
import java.util.Scanner;

public class Problema003 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        lector.useLocale(Locale.US);

        // Variables
        double vv, igv, pv;

        // Entrada
        System.out.print("Valor de venta: ");
        vv = lector.nextDouble();

        // Proceso
        igv = vv * 0.19;
        pv = vv + igv;

        // Salida
        System.out.println();
        System.out.println("IGV: " + igv);
        System.out.println("Precio de venta: " + pv);

        lector.close();
    }
}
