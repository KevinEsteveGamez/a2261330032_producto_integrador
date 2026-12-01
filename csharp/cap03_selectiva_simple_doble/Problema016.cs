// Problema 016: Mayor de tres numeros enteros
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema016
{
    static void Main(string[] args)
    {
        // Variables
        int n1, n2, n3, m;

        // Entrada
        Console.Write("Numero 1: ");
        n1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 2: ");
        n2 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 3: ");
        n3 = int.Parse(Console.ReadLine().Trim());

        // Proceso
        if (n1 > n2)
        {
            if (n1 > n3)
            {
                m = n1;
            }
            else
            {
                m = n3;
            }
        }
        else
        {
            if (n2 > n3)
            {
                m = n2;
            }
            else
            {
                m = n3;
            }
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Mayor: " + m);
    }
}
