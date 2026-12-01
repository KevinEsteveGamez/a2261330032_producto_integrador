// Problema 064: Suma de serie de fracciones i/(i+1)
// Capitulo 6: Estructura repetitiva Para
import java.util.Locale;
import java.util.Scanner;

public class Problema064 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: acumular la serie 1/2 + 2/3 + ... + (numero-1)/numero
        double suma = 0.0;
        for (int i = 1; i <= numero - 1; i++) {
            suma += (double) i / (i + 1);
        }

        // Salida de resultados
        System.out.println();
        System.out.println(String.format(Locale.US, "Suma: %.6f", suma));

        lector.close();
    }
}
