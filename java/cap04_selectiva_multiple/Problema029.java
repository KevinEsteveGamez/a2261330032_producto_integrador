// Problema 029: Determinar si una letra es vocal (selectiva multiple)
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema029 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Letra: ");
        char letra = lector.next().charAt(0);

        // Proceso
        String resultado;
        if (letra == 'a' || letra == 'A') {
            resultado = "ES VOCAL";
        } else if (letra == 'e' || letra == 'E') {
            resultado = "ES VOCAL";
        } else if (letra == 'i' || letra == 'I') {
            resultado = "ES VOCAL";
        } else if (letra == 'o' || letra == 'O') {
            resultado = "ES VOCAL";
        } else if (letra == 'u' || letra == 'U') {
            resultado = "ES VOCAL";
        } else {
            resultado = "NO ES VOCAL";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + resultado);
        lector.close();
    }
}
