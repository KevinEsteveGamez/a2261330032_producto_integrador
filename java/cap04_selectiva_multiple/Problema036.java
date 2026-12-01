// Problema 036: Precio por calidad y producto
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema036 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Calidad: ");
        int calidad = lector.nextInt();
        System.out.print("Producto: ");
        int producto = lector.nextInt();

        // Proceso
        int precio = 0;
        switch (calidad) {
            case 1:
                switch (producto) {
                    case 1:
                        precio = 5000;
                        break;
                    case 2:
                        precio = 4500;
                        break;
                    case 3:
                        precio = 4000;
                        break;
                    default:
                        precio = 0;
                        break;
                }
                break;
            case 2:
                switch (producto) {
                    case 1:
                        precio = 4500;
                        break;
                    case 2:
                        precio = 4000;
                        break;
                    case 3:
                        precio = 3500;
                        break;
                    default:
                        precio = 0;
                        break;
                }
                break;
            case 3:
                switch (producto) {
                    case 1:
                        precio = 4000;
                        break;
                    case 2:
                        precio = 3500;
                        break;
                    case 3:
                        precio = 3000;
                        break;
                    default:
                        precio = 0;
                        break;
                }
                break;
            default:
                precio = 0;
                break;
        }

        // Salida
        System.out.println();
        System.out.println("Precio: " + precio);
        lector.close();
    }
}
