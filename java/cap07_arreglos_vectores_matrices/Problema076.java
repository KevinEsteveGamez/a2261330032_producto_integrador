// Problema 076: Elementos comunes entre dos vectores A y B
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema076 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[] arregloA = new int[4];
        int[] arregloB = new int[4];

        // Entrada de datos del arreglo A
        System.out.println("Arreglo A");
        System.out.println("==========");
        for (int i = 0; i < arregloA.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            arregloA[i] = lector.nextInt();
        }

        // Entrada de datos del arreglo B
        System.out.println();
        System.out.println("Arreglo B");
        System.out.println("==========");
        for (int i = 0; i < arregloB.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            arregloB[i] = lector.nextInt();
        }

        // Proceso: contar cuantos elementos de A se encuentran en B
        int cantidad = 0;
        for (int i = 0; i < arregloA.length; i++) {
            for (int j = 0; j < arregloB.length; j++) {
                if (arregloA[i] == arregloB[j]) {
                    cantidad++;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cantidad: " + cantidad);

        lector.close();
    }
}
