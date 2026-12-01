// Problema 074: Cantidad de numeros primos en un vector
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema074 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[] numeros = new int[5];

        // Entrada de datos
        for (int i = 0; i < numeros.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            numeros[i] = lector.nextInt();
        }

        // Proceso: contar cuantos elementos del vector son primos
        int cantidad = 0;
        for (int i = 0; i < numeros.length; i++) {
            boolean esPrimo = numeros[i] >= 2;
            if (esPrimo) {
                for (int j = 2; j <= numeros[i] / 2; j++) {
                    if (numeros[i] % j == 0) {
                        esPrimo = false;
                        break;
                    }
                }
            }
            if (esPrimo) {
                cantidad++;
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cantidad: " + cantidad);

        lector.close();
    }
}
