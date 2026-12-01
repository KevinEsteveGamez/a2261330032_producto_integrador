import java.util.Scanner;

// Problema 101: Suma de vector de 5 enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
public class Problema101 {
    // Funcion para sumar los elementos de un vector de 5 enteros
    public static int sumar(int[] num) {
        int s = 0;
        for (int i = 0; i < 5; i++) {
            s = s + num[i];
        }
        return s;
    }

    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables y Arreglo
        int[] n = new int[5];
        int s;

        // Entrada
        for (int i = 0; i < 5; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            n[i] = Integer.parseInt(lector.nextLine().trim());
        }

        // Proceso
        s = sumar(n);

        // Salida
        System.out.println();
        System.out.println("Suma: " + s);

        lector.close();
    }
}
