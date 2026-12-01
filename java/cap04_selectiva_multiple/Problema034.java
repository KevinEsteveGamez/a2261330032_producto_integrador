// Problema 034: Importe de examen de admision
// Capitulo 4: Estructura selectiva multiple

import java.util.Scanner;

public class Problema034 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Entrada
        System.out.print("Colegio: ");
        char colegio = Character.toUpperCase(lector.next().charAt(0));
        System.out.print("Nivel: ");
        char nivel = Character.toUpperCase(lector.next().charAt(0));

        // Proceso
        int montoPagar = 0;
        switch (colegio) {
            case 'N':
                switch (nivel) {
                    case 'A':
                        montoPagar = 300;
                        break;
                    case 'B':
                        montoPagar = 200;
                        break;
                    case 'C':
                        montoPagar = 100;
                        break;
                    default:
                        montoPagar = 0;
                        break;
                }
                break;
            case 'P':
                switch (nivel) {
                    case 'A':
                        montoPagar = 400;
                        break;
                    case 'B':
                        montoPagar = 300;
                        break;
                    case 'C':
                        montoPagar = 200;
                        break;
                    default:
                        montoPagar = 0;
                        break;
                }
                break;
            default:
                montoPagar = 0;
                break;
        }

        // Salida
        System.out.println();
        System.out.println("Monto a pagar: " + montoPagar);
        lector.close();
    }
}
