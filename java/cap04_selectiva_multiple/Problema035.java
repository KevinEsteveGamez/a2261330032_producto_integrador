// Problema 035: Nombre del mes y cantidad de dias (con anio bisiesto)
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema035 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Mes: ");
        int mes = lector.nextInt();
        System.out.print("Anio: ");
        int anio = lector.nextInt();

        // Proceso
        int dias = 0;
        String nombreMes = "";
        switch (mes) {
            case 1:
                dias = 31;
                nombreMes = "ENERO";
                break;
            case 2:
                if (anio % 4 == 0 && (anio % 100 != 0 || anio % 400 == 0)) {
                    dias = 29;
                } else {
                    dias = 28;
                }
                nombreMes = "FEBRERO";
                break;
            case 3:
                dias = 31;
                nombreMes = "MARZO";
                break;
            case 4:
                dias = 30;
                nombreMes = "ABRIL";
                break;
            case 5:
                dias = 31;
                nombreMes = "MAYO";
                break;
            case 6:
                dias = 30;
                nombreMes = "JUNIO";
                break;
            case 7:
                dias = 31;
                nombreMes = "JULIO";
                break;
            case 8:
                dias = 31;
                nombreMes = "AGOSTO";
                break;
            case 9:
                dias = 30;
                nombreMes = "SEPTIEMBRE";
                break;
            case 10:
                dias = 31;
                nombreMes = "OCTUBRE";
                break;
            case 11:
                dias = 30;
                nombreMes = "NOVIEMBRE";
                break;
            case 12:
                dias = 31;
                nombreMes = "DICIEMBRE";
                break;
            default:
                break;
        }

        // Salida
        System.out.println();
        System.out.println("Mes: " + nombreMes);
        System.out.println("Dias: " + dias);
        lector.close();
    }
}
