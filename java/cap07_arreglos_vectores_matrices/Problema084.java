// Problema 084: Ordenar cada columna de una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema084 {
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

        // Proceso: ordenar cada columna mediante metodo burbuja
        int limiteSup = 2;
        for (int i = 0; i < limiteSup; i++) {
            for (int j = 0; j < limiteSup; j++) {
                if (matriz[j][0] > matriz[j + 1][0]) {
                    int temporal = matriz[j][0];
                    matriz[j][0] = matriz[j + 1][0];
                    matriz[j + 1][0] = temporal;
                }
                if (matriz[j][1] > matriz[j + 1][1]) {
                    int temporal = matriz[j][1];
                    matriz[j][1] = matriz[j + 1][1];
                    matriz[j + 1][1] = temporal;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Ordenado por columnas");
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 2; j++) {
                System.out.println("Numero (" + i + "," + j + "): " + matriz[i][j]);
            }
        }

        lector.close();
    }
}
