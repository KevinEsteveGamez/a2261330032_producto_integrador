// Problema 002: Cociente y residuo de dos numeros enteros
// Capitulo 2: Estructura secuencial

using System;

class Problema002
{
    static void Main(string[] args)
    {
        // Variables
        int n1, n2, c, r;

        // Entrada
        Console.Write("Numero 1: ");
        n1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 2: ");
        n2 = int.Parse(Console.ReadLine().Trim());

        // Proceso
        c = n1 / n2;
        r = n1 % n2;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cociente: " + c);
        Console.WriteLine("Residuo: " + r);
    }
}
