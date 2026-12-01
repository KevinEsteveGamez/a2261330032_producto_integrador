// Problema 047: Digito mayor de un numero
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema047 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int mayor = 0;
        while (numero > 0) {
            int digito = numero % 10;
            if (digito > mayor) {
                mayor = digito;
            }
            numero = numero / 10;
        }

        // Salida
        System.out.println();
        System.out.println("Digito mayor: " + mayor);
        lector.close();
    }
}
