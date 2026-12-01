// Problema 041: Suma de los primeros N numeros naturales (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema041 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int suma = 0;
        int indice = 1;
        while (indice <= numero) {
            suma = suma + indice;
            indice = indice + 1;
        }

        // Salida
        System.out.println();
        System.out.println("Suma: " + suma);
        lector.close();
    }
}
