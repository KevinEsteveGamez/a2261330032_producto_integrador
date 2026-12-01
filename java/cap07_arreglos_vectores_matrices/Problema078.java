// Problema 078: Suma de elementos de una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema078 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[][] matriz = new int[3][2];

        // Entrada de datos
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 2; j++) {
                System.out.print("Numero (" + i + "," + j + "): ");
                matriz[i][j] = lector.nextInt();
            }
        }

        // Proceso: sumar todos los elementos de la matriz 3x2
        int suma = 0;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 2; j++) {
                suma += matriz[i][j];
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Suma: " + suma);

        lector.close();
    }
}
