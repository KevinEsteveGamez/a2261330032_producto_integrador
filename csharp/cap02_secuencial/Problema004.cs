// Problema 004: Potencia de a elevado a n
// Capitulo 2: Estructura secuencial

using System;

class Problema004
{
    static void Main(string[] args)
    {
        // Variables
        int a, n;
        long p;

        // Entrada
        Console.Write("a: ");
        a = int.Parse(Console.ReadLine().Trim());
        Console.Write("n: ");
        n = int.Parse(Console.ReadLine().Trim());

        // Proceso
        p = (long)Math.Round(Math.Pow(a, n));

        // Salida
        Console.WriteLine();
        Console.WriteLine("Potencia: " + p);
    }
}
