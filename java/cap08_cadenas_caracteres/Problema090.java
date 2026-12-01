import java.util.Scanner;

// Problema 90: Clasificar caracter (letra, numero o simbolo)
// Capitulo 8: Cadenas de caracteres
public class Problema090 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String entrada, r;
        char c;
        int a;

        // Entrada
        System.out.print("Caracter: ");
        entrada = lector.nextLine();
        c = entrada.length() > 0 ? Character.toUpperCase(entrada.charAt(0)) : '\0';

        // Proceso
        a = (int) c;
        if (a >= 48 && a <= 57) {
            r = "ES NUMERO";
        } else if (a >= 65 && a <= 90) {
            r = "ES LETRA";
        } else {
            r = "ES SIMBOLO";
        }

        // Salida
        System.out.println();
        System.out.println("Resultado: " + r);

        lector.close();
    }
}
