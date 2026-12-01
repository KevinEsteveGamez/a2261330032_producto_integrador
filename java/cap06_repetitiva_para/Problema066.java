// Problema 066: Multiplos de M en un rango
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema066 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Num. Inicial: ");
        int numInicial = lector.nextInt();
        System.out.print("Num. Final: ");
        int numFinal = lector.nextInt();
        System.out.print("Num. Multiplo: ");
        int numMultiplo = lector.nextInt();

        // Proceso: contar multiplos de numMultiplo en el rango
        int cantidad = 0;
        if (numMultiplo != 0) {
            for (int i = numInicial; i <= numFinal; i++) {
                if (i % numMultiplo == 0) {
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
