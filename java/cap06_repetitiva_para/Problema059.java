// Problema 059: Cantidad de multiplos de 5 hasta N (Para)
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema059 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: recorrer multiplos de 5 hasta numero con incremento 5
        int cantidad = 0;
        for (int i = 5; i <= numero; i += 5) {
            cantidad++;
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cantidad: " + cantidad);

        lector.close();
    }
}
