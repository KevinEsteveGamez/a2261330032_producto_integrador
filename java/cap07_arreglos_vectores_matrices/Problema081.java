// Problema 081: Busqueda secuencial en una matriz 4x3
// Capitulo 7: Arreglos (vectores y matrices)
import java.util.Scanner;

public class Problema081 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);
        int[][] matriz = new int[4][3];

        // Entrada de datos
        for (int i = 0; i < 4; i++) {
            for (int j = 0; j < 3; j++) {
                System.out.print("Numero (" + i + "," + j + "): ");
                matriz[i][j] = lector.nextInt();
            }
        }
        System.out.print("Numero a buscar: ");
        int numBuscar = lector.nextInt();

        // Proceso: busqueda secuencial en matriz 4x3 (posiciones base 0)
        String respuesta = "NO EXISTE";
        int pos1 = -1;
        int pos2 = -1;
        boolean encontrado = false;
        for (int i = 0; i < 4 && !encontrado; i++) {
            for (int j = 0; j < 3; j++) {
                if (matriz[i][j] == numBuscar) {
                    respuesta = "SI EXISTE";
                    pos1 = i;
                    pos2 = j;
                    encontrado = true;
                    break;
                }
            }
        }

        // Salida de resultados
        System.out.println();
        System.out.println("Respuesta: " + respuesta);
        System.out.println("Posicion 1era Dim.: " + pos1);
        System.out.println("Posicion 2da Dim.: " + pos2);

        lector.close();
    }
}
