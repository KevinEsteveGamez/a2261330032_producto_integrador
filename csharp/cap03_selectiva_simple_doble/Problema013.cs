// Problema 013: Determinar si un caracter es vocal
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema013
{
    static void Main(string[] args)
    {
        // Variables
        char c;
        string r;

        // Entrada
        Console.Write("Caracter: ");
        c = Console.ReadLine().Trim()[0];

        // Proceso
        r = "NO ES VOCAL";
        if (c == 'a' || c == 'A')
        {
            r = "ES VOCAL";
        }
        if (c == 'e' || c == 'E')
        {
            r = "ES VOCAL";
        }
        if (c == 'i' || c == 'I')
        {
            r = "ES VOCAL";
        }
        if (c == 'o' || c == 'O')
        {
            r = "ES VOCAL";
        }
        if (c == 'u' || c == 'U')
        {
            r = "ES VOCAL";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + r);
    }
}
