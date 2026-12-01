// Problema 046: Cantidad de digitos pares de un numero
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema046 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int cantidad = 0;
        while (numero > 0) {
            int digito = numero % 10;
            if (digito % 2 == 0) {
                cantidad = cantidad + 1;
            }
            numero = numero / 10;
        }

        // Salida
        System.out.println();
        System.out.println("Cant. Digito pares: " + cantidad);
        lector.close();
    }
}
