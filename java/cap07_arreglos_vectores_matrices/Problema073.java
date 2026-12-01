// Problema 073: Multiplos de un divisor en un vector de 5 numeros
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema073 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[] numeros = new int[5];

        // Entrada de datos
        for (int i = 0; i < numeros.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            numeros[i] = lector.nextInt();
        }
        System.out.print("Divisor: ");
        int divisor = lector.nextInt();

        // Proceso: contar cuantos elementos son multiplos del divisor
        int cantidad = 0;
        if (divisor != 0) {
            for (int i = 0; i < numeros.length; i++) {
                if (numeros[i] % divisor == 0) {
                    cantidad++;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cantidad: " + cantidad);

        lector.close();
    }
}
