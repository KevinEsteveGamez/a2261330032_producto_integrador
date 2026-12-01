// Problema 012: Numero positivo, negativo o neutro
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema012
{
    static void Main(string[] args)
    {
        // Variables
        int n;
        string r = "";

        // Entrada
        Console.Write("Numero: ");
        n = int.Parse(Console.ReadLine().Trim());

        // Proceso
        if (n > 0)
        {
            r = "POSITIVO";
        }
        if (n < 0)
        {
            r = "NEGATIVO";
        }
        if (n == 0)
        {
            r = "NEUTRO";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + r);
    }
}
