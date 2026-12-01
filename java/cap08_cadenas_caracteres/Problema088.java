import java.util.Scanner;

// Problema 88: Codigo ASCII de un caracter
// Capitulo 8: Cadenas de caracteres
public class Problema088 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String entrada;
        char c;
        int a;

        // Entrada
        System.out.print("Caracter: ");
        entrada = lector.nextLine();
        c = entrada.length() > 0 ? entrada.charAt(0) : '\0';

        // Proceso
        a = (int) c;

        // Salida
        System.out.println();
        System.out.println("ASCII: " + a);

        lector.close();
    }
}
