import java.util.Scanner;

// Problema 93: Contar repeticiones de una letra en una frase
// Capitulo 8: Cadenas de caracteres
public class Problema093 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String f, l, letraMayus;
        int c, i;

        // Entrada
        System.out.print("Frase: ");
        f = lector.nextLine();
        System.out.print("Letra: ");
        l = lector.nextLine();

        // Proceso
        letraMayus = l.length() > 0 ? l.substring(0, 1).toUpperCase() : "";
        c = 0;
        for (i = 0; i < f.length(); i++) {
            if (f.substring(i, i + 1).toUpperCase().equals(letraMayus)) {
                c = c + 1;
            }
        }

        // Salida
        System.out.println();
        System.out.println("Cantidad: " + c);

        lector.close();
    }
}
