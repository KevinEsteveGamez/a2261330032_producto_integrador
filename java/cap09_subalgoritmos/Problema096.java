import java.util.Scanner;

// Problema 96: Suma de dos enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
public class Problema096 {
    // Funcion para sumar dos enteros
    public static int sumar(int num1, int num2) {
        int s = num1 + num2;
        return s;
    }

    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n1, n2, s;

        // Entrada
        System.out.print("Numero 1: ");
        n1 = Integer.parseInt(lector.nextLine().trim());
        System.out.print("Numero 2: ");
        n2 = Integer.parseInt(lector.nextLine().trim());

        // Proceso
        s = sumar(n1, n2);

        // Salida
        System.out.println();
        System.out.println("Suma: " + s);

        lector.close();
    }
}
