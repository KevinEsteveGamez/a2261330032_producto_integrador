// Problema 027: Digito en letras (0 al 9)
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema027 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Numero: ");
        int numero = lector.nextInt();

        // Proceso
        String letra;
        switch (numero) {
            case 0:
                letra = "CERO";
                break;
            case 1:
                letra = "UNO";
                break;
            case 2:
                letra = "DOS";
                break;
            case 3:
                letra = "TRES";
                break;
            case 4:
                letra = "CUATRO";
                break;
            case 5:
                letra = "CINCO";
                break;
            case 6:
                letra = "SEIS";
                break;
            case 7:
                letra = "SIETE";
                break;
            case 8:
                letra = "OCHO";
                break;
            case 9:
                letra = "NUEVE";
                break;
            default:
                letra = "";
                break;
        }

        // Salida
        System.out.println();
        System.out.println("Letra: " + letra);
        lector.close();
    }
}
