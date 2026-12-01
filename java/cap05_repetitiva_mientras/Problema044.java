// Problema 044: Cantidad de multiplos de 5 hasta N (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema044 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int cantidad = 0;
        int indice = 1;
        while (indice <= numero) {
            if (indice % 5 == 0) {
                cantidad = cantidad + 1;
            }
            indice = indice + 1;
        }

        // Salida
        System.out.println();
        System.out.println("Cantidad: " + cantidad);
        lector.close();
    }
}
