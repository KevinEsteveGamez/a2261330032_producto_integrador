// Problema 070: Multiplo antecesor de un numero
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema070 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();
        System.out.print("Divisor: ");
        int divisor = lector.nextInt();

        // Proceso: recorrer en orden descendente desde numero-1 hasta 1
        int respuesta = 0;
        if (divisor != 0) {
            for (int i = numero - 1; i >= 1; i--) {
                if (i % divisor == 0) {
                    respuesta = i;
                    break;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Respuesta: " + respuesta);

        lector.close();
    }
}
