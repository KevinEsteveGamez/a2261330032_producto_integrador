// Problema 008: Interes compuesto
// Capitulo 2: Estructura secuencial

using System;
using System.Globalization;

class Problema008
{
    static void Main(string[] args)
    {
        // Variables
        double c, r, t, i, m;

        // Entrada
        Console.Write("Capital: ");
        c = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);
        Console.Write("Tasa de interes: ");
        r = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);
        Console.Write("Tiempo: ");
        t = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);

        // Proceso
        m = Math.Pow(1.0 + r / 100.0, t) * c;
        i = m - c;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Interes: " + i.ToString("F3", CultureInfo.InvariantCulture));
        Console.WriteLine("Monto: " + m.ToString("F3", CultureInfo.InvariantCulture));
    }
}
