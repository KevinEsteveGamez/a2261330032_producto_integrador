// Problema 031: Categoria de un alumno segun promedio
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema031 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Promedio: ");
        int promedio = lector.nextInt();

        // Proceso
        String categoria = "";
        if (promedio >= 0 && promedio <= 5) {
            categoria = "PESIMO";
        } else if (promedio >= 6 && promedio <= 10) {
            categoria = "MALO";
        } else if (promedio >= 11 && promedio <= 14) {
            categoria = "REGULAR";
        } else if (promedio >= 15 && promedio <= 17) {
            categoria = "BUENO";
        } else if (promedio >= 18 && promedio <= 20) {
            categoria = "EXCELENTE";
        }

        // Salida
        System.out.println();
        System.out.println("Categoria: " + categoria);
        lector.close();
    }
}
