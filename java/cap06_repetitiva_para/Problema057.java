// Problema 057: Cantidad de enteros en un rango (Para)
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema057 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Num. Inicial: ");
        int numInicial = lector.nextInt();
        System.out.print("Num. Final: ");
        int numFinal = lector.nextInt();

        // Proceso: contar enteros estrictamente entre numInicial y numFinal
        int cantidad = 0;
        int inicio = numInicial + 1;
        int fin = numFinal - 1;
        for (int i = inicio; i <= fin; i++) {
            cantidad++;
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cantidad: " + cantidad);

        lector.close();
    }
}
