// Problema 001: Suma de dos numeros enteros
// Capitulo 2: Estructura secuencial

using System;

class Problema001
{
    static void Main(string[] args)
    {
        // Variables
        int n1, n2, s;

        // Entrada
        Console.Write("Numero 1: ");
        n1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 2: ");
        n2 = int.Parse(Console.ReadLine().Trim());

        // Proceso
        s = n1 + n2;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Suma: " + s);
    }
}
