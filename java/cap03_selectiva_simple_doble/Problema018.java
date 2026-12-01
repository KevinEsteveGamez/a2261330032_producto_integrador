// Problema 018: Ordenar tres numeros (mayor, intermedio y menor)
// Capitulo 3: Estructura selectiva simple y doble

import java.util.Scanner;

public class Problema018 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n1, n2, n3, mayor, inter, menor;

        // Entrada
        System.out.print("Numero 1: ");
        n1 = lector.nextInt();
        System.out.print("Numero 2: ");
        n2 = lector.nextInt();
        System.out.print("Numero 3: ");
        n3 = lector.nextInt();

        // Proceso
        if (n1 > n2 && n1 > n3) {
            mayor = n1;
        } else {
            if (n2 > n1 && n2 > n3) {
                mayor = n2;
            } else {
                mayor = n3;
            }
        }

        if (n1 < n2 && n1 < n3) {
            menor = n1;
        } else {
            if (n2 < n1 && n2 < n3) {
                menor = n2;
            } else {
                menor = n3;
            }
        }

        inter = (n1 + n2 + n3) - (mayor + menor);

        // Salida
        System.out.println();
        System.out.println("Mayor: " + mayor);
        System.out.println("Intermedio: " + inter);
        System.out.println("Menor: " + menor);

        lector.close();
    }
}
