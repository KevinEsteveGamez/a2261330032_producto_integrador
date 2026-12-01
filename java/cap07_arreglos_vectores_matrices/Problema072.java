// Problema 072: Numero mayor en un vector de 5 elementos
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema072 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[] numeros = new int[5];

        // Entrada de datos
        for (int i = 0; i < numeros.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            numeros[i] = lector.nextInt();
        }

        // Proceso: inicializar mayor con el primer elemento del vector
        int mayor = numeros[0];
        for (int i = 0; i < numeros.length; i++) {
            if (numeros[i] > mayor) {
                mayor = numeros[i];
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Mayor: " + mayor);

        lector.close();
    }
}
