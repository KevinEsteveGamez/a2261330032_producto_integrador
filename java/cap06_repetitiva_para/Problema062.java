// Problema 062: Determinar si un numero es perfecto
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema062 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso: sumar los divisores propios del numero
        int sumaDivisores = 0;
        for (int i = 1; i <= numero / 2; i++) {
            if (numero % i == 0) {
                sumaDivisores += i;
            }
        }

        String resultado;
        if (numero > 0 && numero == sumaDivisores) {
            resultado = "PERFECTO";
        } else {
            resultado = "NO ES PERFECTO";
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Resultado: " + resultado);

        lector.close();
    }
}
