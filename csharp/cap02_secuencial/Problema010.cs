// Problema 010: Conversion de segundos a horas, minutos y segundos
// Capitulo 2: Estructura secuencial

using System;

class Problema010
{
    static void Main(string[] args)
    {
        // Constantes
        const int HORA = 3600;
        const int MINUTO = 60;

        // Variables
        int t, h, m, s;

        // Entrada
        Console.Write("Tiempo en segundos: ");
        t = int.Parse(Console.ReadLine().Trim());

        // Proceso
        h = t / HORA;
        t = t % HORA;
        m = t / MINUTO;
        s = t % MINUTO;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Hora: " + h);
        Console.WriteLine("Minuto: " + m);
        Console.WriteLine("Segundo: " + s);
    }
}
