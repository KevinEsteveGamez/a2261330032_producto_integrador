// Problema 069: Cantidad de numeros primos hasta N
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema069 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: contar cuantos numeros primos hay de 2 hasta numero
        int cantidad = 0;
        for (int i = 2; i <= numero; i++) {
            boolean esPrimo = true;
            for (int j = 2; j <= i / 2; j++) {
                if (i % j == 0) {
                    esPrimo = false;
                    break;
                }
            }
            if (esPrimo) {
                cantidad++;
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Cantidad: " + cantidad);

        lector.close();
    }
}
