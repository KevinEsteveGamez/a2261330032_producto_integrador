// Problema 085: Ordenar todos los elementos de una matriz 3x3
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema085 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[][] matriz = new int[3][3];
        int[] vectorAux = new int[9];

        // Entrada de datos
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                System.out.print("Numero (" + i + "," + j + "): ");
                matriz[i][j] = lector.nextInt();
            }
        }

        // Proceso: aplanar la matriz 3x3 en un vector de 9 elementos
        int indice = 0;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                vectorAux[indice] = matriz[i][j];
                indice++;
            }
        }

        // Ordenamiento burbuja sobre el vector auxiliar
        int limiteSup = vectorAux.length - 1;
        for (int i = 0; i < limiteSup; i++) {
            for (int j = 0; j < limiteSup; j++) {
                if (vectorAux[j] > vectorAux[j + 1]) {
                    int temporal = vectorAux[j + 1];
                    vectorAux[j + 1] = vectorAux[j];
                    vectorAux[j] = temporal;
                }
            }
        }

        // Regresar el vector ordenado a la matriz 3x3
        indice = 0;
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                matriz[i][j] = vectorAux[indice];
                indice++;
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Ordenado");
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                System.out.println("Numero (" + i + "," + j + "): " + matriz[i][j]);
            }
        }

        lector.close();
    }
}
