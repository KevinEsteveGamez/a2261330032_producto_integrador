// Problema 014: Multiplo de 3 y 5
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema014
{
    static void Main(string[] args)
    {
        // Variables
        int n;
        string r;

        // Entrada
        Console.Write("Numero: ");
        n = int.Parse(Console.ReadLine().Trim());

        // Proceso
        if (n % 3 == 0 && n % 5 == 0)
        {
            r = "SI ES MULTIPLO DE 3 Y 5";
        }
        else
        {
            r = "NO ES MULTIPLO DE 3 Y 5";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + r);
    }
}
