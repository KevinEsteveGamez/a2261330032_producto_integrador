// Problema 006: Inverso de un numero de 5 digitos
// Capitulo 2: Estructura secuencial

import java.util.Scanner;

public class Problema006 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        long n, ni, r;

        // Entrada
        System.out.print("Numero: ");
        n = lector.nextLong();

        // Proceso (4 divisiones sucesivas entre 10)
        r = n % 10;
        n = n / 10;
        ni = r * 10;

        r = n % 10;
        n = n / 10;
        ni = (ni + r) * 10;

        r = n % 10;
        n = n / 10;
        ni = (ni + r) * 10;

        r = n % 10;
        n = n / 10;
        ni = (ni + r) * 10;

        ni = ni + n;

        // Salida
        System.out.println();
        System.out.println("Inverso: " + ni);

        lector.close();
    }
}
