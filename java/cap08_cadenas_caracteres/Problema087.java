import java.util.Scanner;

// Problema 87: Nombre y apellido en mayuscula separados por coma
// Capitulo 8: Cadenas de caracteres
public class Problema087 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String nom, ape, nomApe;

        // Entrada
        System.out.print("Nombre: ");
        nom = lector.nextLine();
        System.out.print("Apellido: ");
        ape = lector.nextLine();

        // Proceso
        nomApe = (nom + ", " + ape).toUpperCase();

        // Salida
        System.out.println();
        System.out.println("Nombre y Apellido: " + nomApe);

        lector.close();
    }
}
