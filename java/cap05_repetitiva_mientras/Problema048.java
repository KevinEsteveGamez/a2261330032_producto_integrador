// Problema 048: Numeros amigos (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema048 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero 1: ");
        int numero1 = lector.nextInt();
        System.out.print("Numero 2: ");
        int numero2 = lector.nextInt();

        // Proceso
        int suma1 = 0;
        int indice = 1;
        while (indice <= numero1 / 2) {
            if (numero1 % indice == 0) {
                suma1 = suma1 + indice;
            }
            indice = indice + 1;
        }

        int suma2 = 0;
        indice = 1;
        while (indice <= numero2 / 2) {
            if (numero2 % indice == 0) {
                suma2 = suma2 + indice;
            }
            indice = indice + 1;
        }

        String resultado;
        if (numero1 == suma2 && numero2 == suma1) {
            resultado = "SON AMIGOS";
        } else {
            resultado = "NO SON AMIGOS";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + resultado);
        lector.close();
    }
}
