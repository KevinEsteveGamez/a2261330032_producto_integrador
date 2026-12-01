// Problema 043: Cantidad de pares en un rango (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema043 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Num. Inicial: ");
        int numInicial = lector.nextInt();
        System.out.print("Num. Final: ");
        int numFinal = lector.nextInt();

        // Proceso
        int cantPares = 0;
        int indice = numInicial + 1;
        while (indice < numFinal) {
            if (indice % 2 == 0) {
                cantPares = cantPares + 1;
            }
            indice = indice + 1;
        }

        // Salida
        System.out.println();
        System.out.println("Cant. Pares: " + cantPares);
        lector.close();
    }
}
