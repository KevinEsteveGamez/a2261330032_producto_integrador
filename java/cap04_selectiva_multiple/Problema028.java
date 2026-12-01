// Problema 028: Calculadora aritmetica basica (+, -, *, /)
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema028 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Operacion: ");
        char operacion = lector.next().charAt(0);
        System.out.print("Numero 1: ");
        int numero1 = lector.nextInt();
        System.out.print("Numero 2: ");
        int numero2 = lector.nextInt();

        // Proceso
        int resultado;
        switch (operacion) {
            case '+':
                resultado = numero1 + numero2;
                break;
            case '-':
                resultado = numero1 - numero2;
                break;
            case '*':
                resultado = numero1 * numero2;
                break;
            case '/':
                if (numero2 != 0) {
                    resultado = numero1 / numero2;
                } else {
                    resultado = 0;
                }
                break;
            default:
                resultado = 0;
                break;
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + resultado);
        lector.close();
    }
}
