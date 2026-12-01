// Problema 024: Ecuacion de segundo grado (raices reales)
// Capitulo 3: Estructura selectiva simple y doble

using System;
using System.Globalization;

class Problema024
{
    static void Main(string[] args)
    {
        // Variables
        double a, b, c, d, x1, x2;

        // Entrada
        Console.Write("a: ");
        a = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);
        Console.Write("b: ");
        b = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);
        Console.Write("c: ");
        c = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);

        // Proceso
        d = Math.Pow(b, 2) - 4.0 * a * c;
        if (a != 0.0 && d >= 0.0)
        {
            x1 = (-b + Math.Sqrt(d)) / (2.0 * a);
            x2 = (-b - Math.Sqrt(d)) / (2.0 * a);
        }
        else
        {
            x1 = 0.0;
            x2 = 0.0;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("x1: " + x1.ToString(CultureInfo.InvariantCulture));
        Console.WriteLine("x2: " + x2.ToString(CultureInfo.InvariantCulture));
    }
}
