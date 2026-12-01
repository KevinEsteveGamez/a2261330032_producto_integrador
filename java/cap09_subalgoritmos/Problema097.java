import java.util.Scanner;

// Problema 97: Mayor de dos enteros con funcion Mayor
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
public class Problema097 {
    // Funcion para determinar el mayor de dos enteros
    public static int mayor(int n1, int n2) {
        int m = 0;
        if (n1 > n2) {
            m = n1;
        }
        if (n2 > n1) {
            m = n2;
        }
        return m;
    }

    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n1, n2, m;

        // Entrada
        System.out.print("Numero 1: ");
        n1 = Integer.parseInt(lector.nextLine().trim());
        System.out.print("Numero 2: ");
        n2 = Integer.parseInt(lector.nextLine().trim());

        // Proceso
        m = mayor(n1, n2);

        // Salida
        System.out.println();
        System.out.println("Mayor: " + m);

        lector.close();
    }
}
