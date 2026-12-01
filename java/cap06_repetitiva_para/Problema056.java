// Problema 056: Suma de los primeros N numeros naturales (Para)
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema056 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: acumular la suma de 1 hasta numero usando for
        int suma = 0;
        for (int i = 1; i <= numero; i++) {
            suma += i;
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Suma: " + suma);

        lector.close();
    }
}
