// Problema 079: Suma de cada columna de una matriz 4x3
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema079 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[][] matriz = new int[4][3];

        // Entrada de datos
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 3; j++) {
                System.out.print("Numero (" + i + "," + j + "): ");
                matriz[i][j] = lector.nextInt();
            }
        }

        // Proceso: acumular la suma de cada columna
        int sumaCol0 = 0;
        int sumaCol1 = 0;
        int sumaCol2 = 0;
        for (int i = 0; i < 4; i++) {
            sumaCol0 += matriz[i][0];
            sumaCol1 += matriz[i][1];
            sumaCol2 += matriz[i][2];
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Suma Col. 0: " + sumaCol0);
        System.out.println("Suma Col. 1: " + sumaCol1);
        System.out.println("Suma Col. 2: " + sumaCol2);

        lector.close();
    }
}
