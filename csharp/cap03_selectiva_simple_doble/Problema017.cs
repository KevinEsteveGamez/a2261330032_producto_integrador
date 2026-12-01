// Problema 017: Doble si es impar o triple si es par
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema017
{
    static void Main(string[] args)
    {
        // Variables
        int n, r;

        // Entrada
        Console.Write("Numero: ");
        n = int.Parse(Console.ReadLine().Trim());

        // Proceso
        if (!(n % 2 == 0))
        {
            r = n * 2;
        }
        else
        {
            r = n * 3;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + r);
    }
}
