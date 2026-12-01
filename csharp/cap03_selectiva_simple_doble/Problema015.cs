// Problema 015: Numero par o impar
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema015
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
        if (n % 2 == 0)
        {
            r = "PAR";
        }
        else
        {
            r = "IMPAR";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + r);
    }
}
