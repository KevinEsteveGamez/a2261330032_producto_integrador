// Problema 051: Cociente y residuo por restas sucesivas
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema051 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numerador: ");
        int numerador = lector.nextInt();
        System.out.print("Denominador: ");
        int denominador = lector.nextInt();

        // Proceso
        int cociente = 0;
        int residuo = numerador;
        while (residuo >= denominador) {
            residuo = residuo - denominador;
            cociente = cociente + 1;
        }

        // Salida
        System.out.println();
        System.out.println("Cociente: " + cociente);
        System.out.println("Residuo: " + residuo);
        lector.close();
    }
}
