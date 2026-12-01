// Problema 061: Cuadrado mediante suma de impares
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema061 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: N^2 = suma de los primeros N impares (2*i - 1)
        int cuadrado = 0;
        for (int i = 1; i <= numero; i++) {
            cuadrado += (2 * i - 1);
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cuadrado: " + cuadrado);

        lector.close();
    }
}
