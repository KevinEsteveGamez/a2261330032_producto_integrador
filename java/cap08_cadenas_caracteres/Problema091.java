import java.util.Scanner;

// Problema 91: Primeros N caracteres de un nombre
// Capitulo 8: Cadenas de caracteres
public class Problema091 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        String n, r;
        int c, limite;

        // Entrada
        System.out.print("Nombre: ");
        n = lector.nextLine();
        System.out.print("Cantidad: ");
        c = Integer.parseInt(lector.nextLine().trim());

        // Proceso
        limite = Math.min(Math.max(c, 0), n.length());
        r = n.substring(0, limite);

        // Salida
        System.out.println();
        System.out.println("Respuesta: " + r);

        lector.close();
    }
}
