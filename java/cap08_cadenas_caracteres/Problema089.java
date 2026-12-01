import java.util.Scanner;

// Problema 89: Determinar si una letra es vocal (usando mayuscula)
// Capitulo 8: Cadenas de caracteres
public class Problema089 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String entrada, r;
        char l;

        // Entrada
        System.out.print("Letra: ");
        entrada = lector.nextLine();
        l = entrada.length() > 0 ? entrada.charAt(0) : ' ';

        // Proceso
        l = Character.toUpperCase(l);
        if (l == 'A' || l == 'E' || l == 'I' || l == 'O' || l == 'U') {
            r = "ES VOCAL";
        } else {
            r = "NO ES VOCAL";
        }

        // Salida
        System.out.println();
        System.out.println("Respuesta: " + r);

        lector.close();
    }
}
