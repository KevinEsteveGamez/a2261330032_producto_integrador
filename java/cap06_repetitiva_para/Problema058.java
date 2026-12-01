// Problema 058: Cantidad de pares en un rango (Para)
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema058 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Num. Inicial: ");
        int numInicial = lector.nextInt();
        System.out.print("Num. Final: ");
        int numFinal = lector.nextInt();

        // Proceso: contar numeros pares estrictamente entre numInicial y numFinal
        int cantPares = 0;
        int inicio = numInicial + 1;
        int fin = numFinal - 1;
        for (int i = inicio; i <= fin; i++) {
            if (i % 2 == 0) {
                cantPares++;
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cant. Pares: " + cantPares);

        lector.close();
    }
}
