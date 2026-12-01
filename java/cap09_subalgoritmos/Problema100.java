import java.util.Scanner;

// Problema 100: Factorial con funcion Factorial
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
public class Problema100 {
    // Funcion para calcular el factorial de un numero entero
    public static long factorial(int num) {
        long f = 1;
        for (int i = 1; i <= num; i++) {
            f = f * i;
        }
        return f;
    }

    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n;
        long f;

        // Entrada
        System.out.print("Numero: ");
        n = Integer.parseInt(lector.nextLine().trim());

        // Proceso
        f = factorial(n);

        // Salida
        System.out.println();
        System.out.println("Factorial: " + f);

        lector.close();
    }
}
