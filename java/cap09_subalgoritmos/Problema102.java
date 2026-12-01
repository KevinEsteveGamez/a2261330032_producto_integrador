import java.util.Scanner;

// Problema 102: Ordenar vector de 4 enteros con procedimiento Ordenar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
public class Problema102 {
    // Procedimiento de ordenamiento burbuja sobre arreglo de 4 enteros
    public static void ordenar(int[] num) {
        int tmp;
        int li = 0;
        int ls = 3;
        for (int i = li; i <= ls - 1; i++) {
            for (int j = li; j <= ls - 1; j++) {
                if (num[j] > num[j + 1]) {
                    tmp = num[j];
                    num[j] = num[j + 1];
                    num[j + 1] = tmp;
                }
            }
        }
    }

    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables y Arreglo
        int[] n = new int[4];

        // Entrada
        for (int i = 0; i < 4; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            n[i] = Integer.parseInt(lector.nextLine().trim());
        }

        // Proceso
        ordenar(n);

        // Salida
        System.out.println();
        System.out.println("Ordenado");
        for (int i = 0; i < 4; i++) {
            System.out.println("Numero " + (i + 1) + ": " + n[i]);
        }

        lector.close();
    }
}
