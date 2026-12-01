// Problema 033: Facultad de ingreso segun puntaje
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema033 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Puntaje: ");
        int puntaje = lector.nextInt();

        // Proceso
        String facultad;
        if (puntaje >= 70 && puntaje <= 79) {
            facultad = "CIENCIAS";
        } else if (puntaje >= 80 && puntaje <= 89) {
            facultad = "INDUSTRIAL";
        } else if (puntaje >= 90 && puntaje <= 99) {
            facultad = "ELECTRONICA";
        } else if (puntaje >= 100) {
            facultad = "SISTEMAS";
        } else {
            facultad = "NINGUNA";
        }

        // Salida
        System.out.println();
        System.out.println("Facultad: " + facultad);
        lector.close();
    }
}
