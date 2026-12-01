// Problema 022: Descuento o recargo segun cliente y forma de pago
// Capitulo 3: Estructura selectiva simple y doble

using System;
using System.Globalization;

class Problema022
{
    static void Main(string[] args)
    {
        // Constantes
        const double DESC_G = 0.15;
        const double DESC_A = 0.20;
        const double REC_G = 0.10;
        const double REC_A = 0.05;

        // Variables
        double mc, m, tp;
        char tc, fp;
        string r;

        // Entrada
        Console.Write("Monto de compra: ");
        mc = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);
        Console.Write("Tipo de cliente: ");
        tc = Console.ReadLine().Trim()[0];
        Console.Write("Forma de pago: ");
        fp = Console.ReadLine().Trim()[0];

        // Proceso
        if (tc == 'G')
        {
            if (fp == 'C')
            {
                m = mc * DESC_G;
                tp = mc - m;
                r = "DESCUENTO 15%";
            }
            else
            {
                m = mc * REC_G;
                tp = mc + m;
                r = "RECARGO 10%";
            }
        }
        else
        {
            if (fp == 'C')
            {
                m = mc * DESC_A;
                tp = mc - m;
                r = "DESCUENTO 20%";
            }
            else
            {
                m = mc * REC_A;
                tp = mc + m;
                r = "RECARGO 5%";
            }
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine(r + ": " + m.ToString(CultureInfo.InvariantCulture));
        Console.WriteLine("Total a pagar: " + tp.ToString(CultureInfo.InvariantCulture));
    }
}
