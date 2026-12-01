// Problema 042: Cantidad de enteros en un rango (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema042 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Num. Inicial: ");
        int numInicial = lector.nextInt();
        System.out.print("Num. Final: ");
        int numFinal = lector.nextInt();

        // Proceso
        int cantidad = 0;
        int indice = numInicial + 1;
        while (indice < numFinal) {
            cantidad = cantidad + 1;
            indice = indice + 1;
        }

        // Salida
        System.out.println();
        System.out.println("Cantidad: " + cantidad);
        lector.close();
    }
}
