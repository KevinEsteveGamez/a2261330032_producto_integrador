// Problema 010: Conversion de segundos a horas, minutos y segundos
// Capitulo 2: Estructura secuencial

import java.util.Scanner;

public class Problema010 {
    public static void main(String[] args) {
        Scanner lector = new Scanner(System.in);

        // Constantes
        final int HORA = 3600;
        final int MINUTO = 60;

        // Variables
        int t, h, m, s;

        // Entrada
        System.out.print("Tiempo en segundos: ");
        t = lector.nextInt();

        // Proceso
        h = t / HORA;
        t = t % HORA;
        m = t / MINUTO;
        s = t % MINUTO;

        // Salida
        System.out.println();
        System.out.println("Hora: " + h);
        System.out.println("Minuto: " + m);
        System.out.println("Segundo: " + s);

        lector.close();
    }
}
