import java.util.Scanner;

// Problema 94: Frase sin espacios en blanco
// Capitulo 8: Cadenas de caracteres
public class Problema094 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String f1, f2, t;
        int i, p;

        // Entrada
        System.out.print("Frase: ");
        f1 = lector.nextLine();

        // Proceso
        p = 0;
        f2 = "";
        for (i = 0; i < f1.length(); i++) {
            if (f1.charAt(i) == ' ') {
                t = f1.substring(p, i);
                p = i + 1;
                f2 = f2 + t;
            }
        }
        t = f1.substring(p);
        f2 = f2 + t;

        // Salida
        System.out.println();
        System.out.println("Frase sin espacios: " + f2);

        lector.close();
    }
}
