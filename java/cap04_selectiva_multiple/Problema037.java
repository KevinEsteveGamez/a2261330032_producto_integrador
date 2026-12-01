// Problema 037: Puntaje en el lanzamiento de tres dados
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema037 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Dado 1: ");
        int dado1 = lector.nextInt();
        System.out.print("Dado 2: ");
        int dado2 = lector.nextInt();
        System.out.print("Dado 3: ");
        int dado3 = lector.nextInt();

        // Proceso
        String premio;
        if (dado1 == 6 && dado2 == 6 && dado3 == 6) {
            premio = "ORO";
        } else if ((dado1 == 6 && dado2 == 6) || (dado1 == 6 && dado3 == 6) || (dado2 == 6 && dado3 == 6)) {
            premio = "PLATA";
        } else if (dado1 == 6 || dado2 == 6 || dado3 == 6) {
            premio = "BRONCE";
        } else {
            premio = "PERDIO";
        }

        // Salida
        System.out.println();
        System.out.println("Premio: " + premio);
        lector.close();
    }
}
