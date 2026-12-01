// Problema 077: Ordenamiento burbuja de 4 numeros
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema077 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[] numeros = new int[4];

        // Entrada de datos
        for (int i = 0; i < numeros.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            numeros[i] = lector.nextInt();
        }

        // Proceso: ordenamiento por intercambio (metodo burbuja)
        int limiteInf = 0;
        int limiteSup = numeros.length - 1;
        for (int i = limiteInf; i < limiteSup; i++) {
            for (int j = limiteInf; j < limiteSup; j++) {
                if (numeros[j] > numeros[j + 1]) {
                    int temporal = numeros[j];
                    numeros[j] = numeros[j + 1];
                    numeros[j + 1] = temporal;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Ordenado");
        for (int i = 0; i < numeros.length; i++) {
            System.out.println("Numero " + (i + 1) + ": " + numeros[i]);
        }

        lector.close();
    }
}
