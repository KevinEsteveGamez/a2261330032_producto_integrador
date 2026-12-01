// Problema 063: Numeros amigos (Para)
// Capitulo 6: Estructura repetitiva Para
import java.util.Scanner;

public class Problema063 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada de datos
        System.out.print("Numero 1: ");
        int numero1 = lector.nextInt();
        System.out.print("Numero 2: ");
        int numero2 = lector.nextInt();

        // Proceso: calcular la suma de divisores propios de cada numero
        int suma1 = 0;
        int suma2 = 0;

        for (int i = 1; i <= numero1 / 2; i++) {
            if (numero1 % i == 0) {
                suma1 += i;
            }
        }

        for (int i = 1; i <= numero2 / 2; i++) {
            if (numero2 % i == 0) {
                suma2 += i;
            }
        }

        String resultado;
        if (numero1 == suma2 && numero2 == suma1) {
            resultado = "SON AMIGOS";
        } else {
            resultado = "NO SON AMIGOS";
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Resultado: " + resultado);

        lector.close();
    }
}
