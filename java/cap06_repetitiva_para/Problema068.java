// Problema 068: Determinar si un numero es primo (Para)
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema068 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: determinar si el numero es primo
        boolean esPrimo = numero >= 2;
        if (esPrimo) {
            for (int i = 2; i <= numero / 2; i++) {
                if (numero % i == 0) {
                    esPrimo = false;
                    break;
                }
            }
        }

        String respuesta = esPrimo ? "ES PRIMO" : "NO ES PRIMO";

        // Salida de resultados
        System.out.println();
        System.out.println("Respuesta: " + respuesta);

        lector.close();
    }
}
