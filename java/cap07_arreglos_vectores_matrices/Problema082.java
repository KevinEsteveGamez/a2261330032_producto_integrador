// Problema 082: Suma de dos matrices 2x2
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema082 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[][] matrizA = new int[2][2];
        int[][] matrizB = new int[2][2];
        int[][] matrizC = new int[2][2];

        // Entrada de datos de la matriz A
        System.out.println("Arreglo A");
        System.out.println("==========");
        for (int i = 0; i < 2; i++) {
            for (int j = 0; j < 2; j++) {
                System.out.print("Numero (" + i + "," + j + "): ");
                matrizA[i][j] = lector.nextInt();
            }
        }

        // Entrada de datos de la matriz B
        System.out.println();
        System.out.println("Arreglo B");
        System.out.println("==========");
        for (int i = 0; i < 2; i++) {
            for (int j = 0; j < 2; j++) {
                System.out.print("Numero (" + i + "," + j + "): ");
                matrizB[i][j] = lector.nextInt();
            }
        }

        // Proceso: sumar matriz A y matriz B en matriz C
        for (int i = 0; i < 2; i++) {
            for (int j = 0; j < 2; j++) {
                matrizC[i][j] = matrizA[i][j] + matrizB[i][j];
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Arreglo C");
        System.out.println("==========");
        for (int i = 0; i < 2; i++) {
            for (int j = 0; j < 2; j++) {
                System.out.println("Numero (" + i + "," + j + "): " + matrizC[i][j]);
            }
        }

        lector.close();
    }
}
