import java.util.Scanner;

// Problema 95: Reemplazar espacios en blanco por asteriscos
// Capitulo 8: Cadenas de caracteres
public class Problema095 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String f1, f2, c;
        int i;

        // Entrada
        System.out.print("Frase: ");
        f1 = lector.nextLine();

        // Proceso
        f2 = "";
        for (i = 0; i < f1.length(); i++) {
            c = f1.substring(i, i + 1);
            if (c.equals(" ")) {
                c = "*";
            }
            f2 = f2 + c;
        }

        // Salida
        System.out.println();
        System.out.println("Frase encriptada: " + f2);

        lector.close();
    }
}
