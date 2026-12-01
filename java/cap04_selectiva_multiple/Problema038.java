// Problema 038: Validacion de una fecha (con anios bisiestos)
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema038 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Dia: ");
        int dia = lector.nextInt();
        System.out.print("Mes: ");
        int mes = lector.nextInt();
        System.out.print("Anio: ");
        int anio = lector.nextInt();

        // Proceso
        int diaMax = 0;
        switch (mes) {
            case 1:
            case 3:
            case 5:
            case 7:
            case 8:
            case 10:
            case 12:
                diaMax = 31;
                break;
            case 4:
            case 6:
            case 9:
            case 11:
                diaMax = 30;
                break;
            case 2:
                if (anio % 4 == 0 && (anio % 100 != 0 || anio % 400 == 0)) {
                    diaMax = 29;
                } else {
                    diaMax = 28;
                }
                break;
            default:
                diaMax = 0;
                break;
        }

        String respuesta;
        if ((dia > 0 && dia <= diaMax) && (mes > 0 && mes < 13) && anio > 0) {
            respuesta = "CORRECTO";
        } else {
            respuesta = "INCORRECTO";
        }

        // Salida
        System.out.println();
        System.out.println("Respuesta: " + respuesta);
        lector.close();
    }
}
