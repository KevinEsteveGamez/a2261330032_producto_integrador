import java.util.Scanner;

// Problema 86: Cantidad de caracteres de un nombre
// Capitulo 8: Cadenas de caracteres
public class Problema086 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String nom;
        int can;

        // Entrada
        System.out.print("Nombre: ");
        nom = lector.nextLine();

        // Proceso
        can = nom.length();

        // Salida
        System.out.println();
        System.out.println("Cantidad: " + can);

        lector.close();
    }
}
