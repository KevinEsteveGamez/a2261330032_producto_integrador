// Problema 050: Numero cubo perfecto (Armstrong)
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema050 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int suma = 0;
        int temporal = numero;
        while (temporal > 0) {
            int digito = temporal % 10;
            temporal = temporal / 10;
            suma = suma + (digito * digito * digito);
        }

        String resultado;
        if (numero == suma) {
            resultado = "CUBO PERFECTO";
        } else {
            resultado = "NO ES CUBO PERFECTO";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + resultado);
        lector.close();
    }
}
