// Problema 007: Suma de los N primeros numeros enteros positivos
// Capitulo 2: Estructura secuencial

import java.util.Scanner;

public class Problema007 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n, s;

        // Entrada
        System.out.print("Numero: ");
        n = lector.nextInt();

        // Proceso
        s = (n * (n + 1)) / 2;

        // Salida
        System.out.println();
        System.out.println("Suma: " + s);

        lector.close();
    }
}
