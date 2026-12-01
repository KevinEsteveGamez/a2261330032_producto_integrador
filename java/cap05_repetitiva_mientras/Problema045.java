// Problema 045: Cantidad de digitos de un numero
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema045 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int cantidad = 0;
        while (numero > 0) {
            numero = numero / 10;
            cantidad = cantidad + 1;
        }

        // Salida
        System.out.println();
        System.out.println("Cant. Digitos: " + cantidad);
        lector.close();
    }
}
