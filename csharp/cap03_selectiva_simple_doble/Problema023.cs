// Problema 023: Ecuacion de primer grado
// Capitulo 3: Estructura selectiva simple y doble

using System;
using System.Globalization;

class Problema023
{
    static void Main(string[] args)
    {
        // Variables
        double a, b, x;

        // Entrada
        Console.Write("a: ");
        a = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);
        Console.Write("b: ");
        b = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);

        // Proceso
        if (a != 0.0)
        {
            x = -b / a;
        }
        else
        {
            x = 0.0;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("x: " + x.ToString(CultureInfo.InvariantCulture));
    }
}
