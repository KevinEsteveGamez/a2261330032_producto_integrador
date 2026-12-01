// Problema 075: Busqueda secuencial en un vector de 7 numeros
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema075 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[] numeros = new int[7];

        // Entrada de datos
        for (int i = 0; i < numeros.length; i++) {
            System.out.print("Numero " + (i + 1) + ": ");
            numeros[i] = lector.nextInt();
        }
        System.out.print("Numero a buscar: ");
        int numBuscar = lector.nextInt();

        // Proceso: busqueda secuencial en el vector (posicion base 0)
        String respuesta = "NO EXISTE";
        int posicion = -1;
        for (int i = 0; i < numeros.length; i++) {
            if (numeros[i] == numBuscar) {
                respuesta = "EXISTE";
                posicion = i;
                break;
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Respuesta: " + respuesta);
        System.out.println("Posicion: " + posicion);

        lector.close();
    }
}
