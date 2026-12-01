// Problema 032: Estacion del anio segun dia y mes
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema032 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Dia: ");
        int dia = lector.nextInt();
        System.out.print("Mes: ");
        int mes = lector.nextInt();

        // Proceso
        String estacion = "";
        switch (mes) {
            case 1:
            case 2:
            case 3:
                estacion = "VERANO";
                if (mes == 3 && dia > 20) {
                    estacion = "OTONO";
                }
                break;
            case 4:
            case 5:
            case 6:
                estacion = "OTONO";
                if (mes == 6 && dia > 21) {
                    estacion = "INVIERNO";
                }
                break;
            case 7:
            case 8:
            case 9:
                estacion = "INVIERNO";
                if (mes == 9 && dia > 22) {
                    estacion = "PRIMAVERA";
                }
                break;
            case 10:
            case 11:
            case 12:
                estacion = "PRIMAVERA";
                if (mes == 12 && dia > 20) {
                    estacion = "VERANO";
                }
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
