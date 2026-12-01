// Problema 080: Cantidad de pares e impares en una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema080 {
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

        // Proceso: contar elementos pares e impares de la matriz
        int cantPares = 0;
        int cantImpares = 0;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 2; j++) {
                if (matriz[i][j] % 2 == 0) {
                    cantPares++;
                } else {
                    cantImpares++;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cant. Pares: " + cantPares);
        System.out.println("Cant. Impares: " + cantImpares);

        lector.close();
    }
}
