// Problema 019: Descuento e impuesto en restaurante (2 rangos)
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Locale;
import java.util.Scanner;

public class Problema019 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        lector.useLocale(Locale.US);

        // Constantes
        final double D1 = 0.1;
        final double D2 = 0.2;
        final double IGV = 0.19;

        // Variables
        double c, m_d, m_igv, p;

        // Entrada
        System.out.print("Consumo: ");
        c = lector.nextDouble();

        // Proceso
        if (c <= 100.0) {
            m_d = c * D1;
        } else {
            m_d = c * D2;
        }
        m_igv = (c - m_d) * IGV;
        p = c - m_d + m_igv;

        // Salida
        System.out.println();
        System.out.println("Monto descuento: " + m_d);
        System.out.println("Impuesto IGV: " + m_igv);
        System.out.println("Importe a pagar: " + p);

        lector.close();
    }
}
