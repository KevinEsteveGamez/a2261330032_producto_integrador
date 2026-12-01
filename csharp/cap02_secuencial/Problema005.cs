// Problema 005: Radicacion de raiz n-esima de a
// Capitulo 2: Estructura secuencial

using System;

class Problema005
{
    static void Main(string[] args)
    {
        // Variables
        long a, r;
        int n;

        // Entrada
        Console.Write("a: ");
        a = long.Parse(Console.ReadLine().Trim());
        Console.Write("n: ");
        n = int.Parse(Console.ReadLine().Trim());

        // Proceso
        r = (long)Math.Round(Math.Pow(a, 1.0 / n));

        // Salida
        Console.WriteLine();
        Console.WriteLine("Radicacion: " + r);
    }
}
