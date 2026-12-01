// Problema 011: Mayor de dos numeros enteros
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema011
{
    static void Main(string[] args)
    {
        // Variables
        int n1, n2, m = 0;

        // Entrada
        Console.Write("Numero 1: ");
        n1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 2: ");
        n2 = int.Parse(Console.ReadLine().Trim());

        // Proceso
        if (n1 > n2)
        {
            m = n1;
        }
        if (n2 > n1)
        {
            m = n2;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Mayor: " + m);
    }
}
