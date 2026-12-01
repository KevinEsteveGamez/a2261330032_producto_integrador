import java.util.Scanner;

// Problema 99: Cantidad de digitos con funcion CantidadDigitos
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
public class Problema099 {
    // Funcion para contar los digitos de un numero entero positivo
    public static int cantidadDigitos(int num) {
        int c = 0;
        while (num > 0) {
            num = num / 10;
            c = c + 1;
        }
        return c;
    }

    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Variables
        int n, c;

        // Entrada
        System.out.print("Numero: ");
        n = Integer.parseInt(lector.nextLine().trim());

        // Proceso
        c = cantidadDigitos(n);

        // Salida
        System.out.println();
        System.out.println("Cant. Digitos: " + c);

        lector.close();
    }
}
