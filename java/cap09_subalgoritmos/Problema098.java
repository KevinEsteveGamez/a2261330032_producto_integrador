import java.util.Scanner;

// Problema 98: Par o impar con procedimiento ParImpar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
public class Problema098 {
    // Procedimiento que devuelve el resultado por referencia mediante arreglo
    public static void parImpar(int num, String[] res) {
        if (num % 2 == 0) {
            res[0] = "PAR";
        } else {
            res[0] = "IMPAR";
        }
    }

    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n;
        String[] r = new String[1];

        // Entrada
        System.out.print("Numero: ");
        n = Integer.parseInt(lector.nextLine().trim());

        // Proceso
        parImpar(n, r);

        // Salida
        System.out.println();
        System.out.println("Resultado: " + r[0]);

        lector.close();
    }
}
