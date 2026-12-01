// Problema 054: Validar si un numero pertenece a una base
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema054 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();
        System.out.print("Base: ");
        int base = lector.nextInt();

        // Proceso
        boolean bandera = true;
        while (numero > 0 && bandera) {
            int digito = numero % 10;
            numero = numero / 10;
            if (digito >= base) {
                bandera = false;
            }
        }

        String resultado;
        if (bandera) {
            resultado = "BASE CORRECTA";
        } else {
            resultado = "BASE INCORRECTA";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + resultado);
        lector.close();
    }
}
