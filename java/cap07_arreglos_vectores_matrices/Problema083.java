// Problema 083: Numero mayor en una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema083 {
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

        // Proceso: inicializar mayor con el primer elemento y buscar el maximo
        int mayor = matriz[0][0];
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 2; j++) {
                if (matriz[i][j] > mayor) {
                    mayor = matriz[i][j];
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Mayor: " + mayor);

        lector.close();
    }
}
