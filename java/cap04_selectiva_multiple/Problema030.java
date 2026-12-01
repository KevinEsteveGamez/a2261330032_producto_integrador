// Problema 030: Estacion del anio segun numero de mes
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema030 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Mes: ");
        int mes = lector.nextInt();

        // Proceso
        String estacion;
        switch (mes) {
            case 1:
            case 2:
            case 3:
                estacion = "VERANO";
                break;
            case 4:
            case 5:
            case 6:
                estacion = "OTONO";
                break;
            case 7:
            case 8:
            case 9:
                estacion = "INVIERNO";
                break;
            case 10:
            case 11:
            case 12:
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
