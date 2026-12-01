// Problema 003: IGV y precio de venta
// Capitulo 2: Estructura secuencial

using System;
using System.Globalization;

class Problema003
{
    static void Main(string[] args)
    {
        // Variables
        double vv, igv, pv;

        // Entrada
        Console.Write("Valor de venta: ");
        vv = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);

        // Proceso
        igv = vv * 0.19;
        pv = vv + igv;

        // Salida
        Console.WriteLine();
        Console.WriteLine("IGV: " + igv.ToString(CultureInfo.InvariantCulture));
        Console.WriteLine("Precio de venta: " + pv.ToString(CultureInfo.InvariantCulture));
    }
}
