// Problema 022: Descuento o recargo segun cliente y forma de pago
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Locale;
import java.util.Scanner;

public class Problema022 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        lector.useLocale(Locale.US);

        // Constantes
        final double DESC_G = 0.15;
        final double DESC_A = 0.20;
        final double REC_G = 0.10;
        final double REC_A = 0.05;

        // Variables
        double mc, m, tp;
        char tc, fp;
        String r;

        // Entrada
        System.out.print("Monto de compra: ");
        mc = lector.nextDouble();
        System.out.print("Tipo de cliente: ");
        tc = lector.next().charAt(0);
        System.out.print("Forma de pago: ");
        fp = lector.next().charAt(0);

        // Proceso
        if (tc == 'G') {
            if (fp == 'C') {
                m = mc * DESC_G;
                tp = mc - m;
                r = "DESCUENTO 15%";
            } else {
                m = mc * REC_G;
                tp = mc + m;
                r = "RECARGO 10%";
            }
        } else {
            if (fp == 'C') {
                m = mc * DESC_A;
                tp = mc - m;
                r = "DESCUENTO 20%";
            } else {
                m = mc * REC_A;
                tp = mc + m;
                r = "RECARGO 5%";
            }
        }

        // Salida
        System.out.println();
        System.out.println(r + ": " + m);
        System.out.println("Total a pagar: " + tp);

        lector.close();
    }
}
