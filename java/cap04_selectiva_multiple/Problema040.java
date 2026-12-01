// Problema 040: Conversion a numeros romanos (< 4000)
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema040 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        String romano = "";
        if (numero > 0 && numero <= 3999) {
            int unidades = numero % 10;
            numero = numero / 10;
            int decenas = numero % 10;
            numero = numero / 10;
            int centenas = numero % 10;
            numero = numero / 10;
            int millares = numero % 10;

            switch (millares) {
                case 1: romano += "M"; break;
                case 2: romano += "MM"; break;
                case 3: romano += "MMM"; break;
                default: break;
            }

            switch (centenas) {
                case 1: romano += "C"; break;
                case 2: romano += "CC"; break;
                case 3: romano += "CCC"; break;
                case 4: romano += "CD"; break;
                case 5: romano += "D"; break;
                case 6: romano += "DC"; break;
                case 7: romano += "DCC"; break;
                case 8: romano += "DCCC"; break;
                case 9: romano += "CM"; break;
                default: break;
            }

            switch (decenas) {
                case 1: romano += "X"; break;
                case 2: romano += "XX"; break;
                case 3: romano += "XXX"; break;
                case 4: romano += "XL"; break;
                case 5: romano += "L"; break;
                case 6: romano += "LX"; break;
                case 7: romano += "LXX"; break;
                case 8: romano += "LXXX"; break;
                case 9: romano += "XC"; break;
                default: break;
            }

            switch (unidades) {
                case 1: romano += "I"; break;
                case 2: romano += "II"; break;
                case 3: romano += "III"; break;
                case 4: romano += "IV"; break;
                case 5: romano += "V"; break;
                case 6: romano += "VI"; break;
                case 7: romano += "VII"; break;
                case 8: romano += "VIII"; break;
                case 9: romano += "IX"; break;
                default: break;
            }
        }

        // Salida
        System.out.println();
        System.out.println("Romano: " + romano);
        lector.close();
    }
}
