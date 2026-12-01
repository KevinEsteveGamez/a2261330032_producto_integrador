// Problema 049: Inverso de un numero entero (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema049 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int inverso = 0;
        while (numero > 0) {
            int digito = numero % 10;
            numero = numero / 10;
            inverso = inverso * 10 + digito;
        }

        // Salida
        System.out.println();
        System.out.println("Inverso: " + inverso);
        lector.close();
    }
}
