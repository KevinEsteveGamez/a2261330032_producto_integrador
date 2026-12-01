// Problema 039: Fecha del dia siguiente
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema039 {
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

        dia = dia + 1;
        if (dia > diaMax) {
            dia = 1;
            mes = mes + 1;
            if (mes == 13) {
                mes = 1;
                anio = anio + 1;
            }
        }

        // Salida
        System.out.println();
        System.out.println("Dia: " + dia);
        System.out.println("Mes: " + mes);
        System.out.println("Anio: " + anio);
        lector.close();
    }
}
