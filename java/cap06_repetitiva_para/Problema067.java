// Problema 067: Factorial de un numero (Para)
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema067 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: calcular el factorial 1 * 2 * ... * numero
        long factorial = 1;
        for (int i = 1; i <= numero; i++) {
            factorial *= i;
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Factorial: " + factorial);

        lector.close();
    }
}
