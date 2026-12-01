// Problema 065: Cantidad de positivos y negativos en un rango
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema065 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Num. Inicial: ");
        int numInicial = lector.nextInt();
        System.out.print("Num. Final: ");
        int numFinal = lector.nextInt();

        // Proceso: contar positivos y negativos en el rango excluyendo 0
        int cantPositivo = 0;
        int cantNegativo = 0;
        for (int i = numInicial; i <= numFinal; i++) {
            if (i != 0) {
                if (i < 0) {
                    cantNegativo++;
                } else {
                    cantPositivo++;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cant. Positivo: " + cantPositivo);
        System.out.println("Cant. Negativo: " + cantNegativo);

        lector.close();
    }
}
