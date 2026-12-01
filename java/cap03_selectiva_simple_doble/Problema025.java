// Problema 025: Hora del siguiente segundo
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema025 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int h, m, s;

        // Entrada
        System.out.print("Hora: ");
        h = lector.nextInt();
        System.out.print("Minuto: ");
        m = lector.nextInt();
        System.out.print("Segundo: ");
        s = lector.nextInt();

        // Proceso
        s = s + 1;
        if (s == 60) {
            s = 0;
            m = m + 1;
            if (m == 60) {
                m = 0;
                h = h + 1;
                if (h == 24) {
                    h = 0;
                }
            }
        }

        // Salida
        System.out.println();
        System.out.println("Hora: " + h);
        System.out.println("Minuto: " + m);
        System.out.println("Segundo: " + s);

        lector.close();
    }
}
