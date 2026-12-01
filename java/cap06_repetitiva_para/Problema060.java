// Problema 060: Suma de pares e impares hasta N
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema060 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: sumar impares y pares hasta numero
        int sumaPares = 0;
        int sumaImpares = 0;
        for (int i = 1; i <= numero; i += 2) {
            sumaImpares += i;
        }
        for (int i = 2; i <= numero; i += 2) {
            sumaPares += i;
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Suma pares: " + sumaPares);
        System.out.println("Suma impares: " + sumaImpares);

        lector.close();
    }
}
