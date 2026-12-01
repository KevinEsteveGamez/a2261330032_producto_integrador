// Problema 007: Suma de los N primeros numeros enteros positivos
// Capitulo 2: Estructura secuencial

using System;

class Problema007
{
    static void Main(string[] args)
    {
        // Variables
        int n, s;

        // Entrada
        Console.Write("Numero: ");
        n = int.Parse(Console.ReadLine().Trim());

        // Proceso
        s = (n * (n + 1)) / 2;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Suma: " + s);
    }
}
