// Problema 052: Numero capicua
// Capitulo 5: Estructura repetitiva Mientras

import java.util.Scanner;

public class Problema052 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        int inverso = 0;
        int temporal = numero;
        while (temporal > 0) {
            int digito = temporal % 10;
            temporal = temporal / 10;
            inverso = inverso * 10 + digito;
        }

        String resultado;
        if (numero == inverso) {
            resultado = "ES CAPICUA";
        } else {
            resultado = "NO ES CAPICUA";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + resultado);
        lector.close();
    }
}
