// Problema 053: Determinar si un numero es primo (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema053 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        boolean bandera = true;
        if (numero < 2) {
            bandera = false;
        }

        int indice = 2;
        while (indice <= numero / 2 && bandera) {
            if (numero % indice == 0) {
                bandera = false;
            }
            indice = indice + 1;
        }

        String respuesta;
        if (bandera) {
            respuesta = "ES PRIMO";
        } else {
            respuesta = "NO ES PRIMO";
        }

        // Salida
        System.out.println();
        System.out.println("Respuesta: " + respuesta);
        lector.close();
    }
}
