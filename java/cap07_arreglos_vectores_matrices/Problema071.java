// Problema 071: Suma de 5 numeros en un vector
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema071 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[] numeros = new int[5];

        // Entrada de datos
        for (int i = 0; i < numeros.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            numeros[i] = lector.nextInt();
        }

        // Proceso: sumar los 5 elementos del vector
        int suma = 0;
        for (int i = 0; i < numeros.length; i++) {
            suma += numeros[i];
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Suma: " + suma);

        lector.close();
    }
}
