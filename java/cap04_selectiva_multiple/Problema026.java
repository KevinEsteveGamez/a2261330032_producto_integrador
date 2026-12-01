// Problema 026: Estacion del anio por numero (1 a 4)
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema026 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        String estacion;
        switch (numero) {
            case 1:
                estacion = "VERANO";
                break;
            case 2:
                estacion = "OTONO";
                break;
            case 3:
                estacion = "INVIERNO";
                break;
            case 4:
                estacion = "PRIMAVERA";
                break;
            default:
                estacion = "";
                break;
        }

        // Salida
        System.out.println();
        System.out.println("Estacion: " + estacion);
        lector.close();
    }
}
