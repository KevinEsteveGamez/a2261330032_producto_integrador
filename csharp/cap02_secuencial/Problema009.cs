// Problema 009: Area de un circulo
// Capitulo 2: Estructura secuencial

using System;
using System.Globalization;

class Problema009
{
    static void Main(string[] args)
    {
        // Constantes
        const double PI = 3.14159;

        // Variables
        double r, a;

        // Entrada
        Console.Write("Radio: ");
        r = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);

        // Proceso
        a = PI * Math.Pow(r, 2);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Area: " + a.ToString(CultureInfo.InvariantCulture));
    }
}
