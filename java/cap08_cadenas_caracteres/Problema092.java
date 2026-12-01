import java.util.Scanner;

// Problema 92: Generar codigo a partir de un nombre
// Capitulo 8: Cadenas de caracteres
public class Problema092 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String n, p, t, u, l, c;

        // Entrada
        System.out.print("Nombre: ");
        n = lector.nextLine();

        // Proceso
        p = n.length() >= 1 ? n.substring(0, 1) : "";
        t = n.length() >= 3 ? n.substring(2, 3) : "";
        u = n.length() >= 1 ? n.substring(n.length() - 1) : "";
        l = String.valueOf(n.length());
        c = p + t + u + l;

        // Salida
        System.out.println();
        System.out.println("Codigo: " + c);

        lector.close();
    }
}
