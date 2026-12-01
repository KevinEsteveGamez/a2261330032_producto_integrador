// Problema 021: Tipo de clima segun temperatura
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema021 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int t;
        String c;

        // Entrada
        System.out.print("Temperatura: ");
        t = lector.nextInt();

        // Proceso
        if (t < 10) {
            c = "FRIO";
        } else {
            if (t >= 10 && t <= 20) {
                c = "NUBLADO";
            } else {
                if (t >= 21 && t <= 30) {
                    c = "CALOR";
                } else {
                    c = "TROPICAL";
                }
            }
        }

        // Salida
        System.out.println();
        System.out.println("Clima: " + c);

        lector.close();
    }
}
