// Problema 019: Descuento e impuesto en restaurante (2 rangos)
// Capitulo 3: Estructura selectiva simple y doble

using System;
using System.Globalization;

class Problema019
{
    static void Main(string[] args)
    {
        // Constantes
        const double D1 = 0.1;
        const double D2 = 0.2;
        const double IGV = 0.19;

        // Variables
        double c, m_d, m_igv, p;

        // Entrada
        Console.Write("Consumo: ");
        c = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);

        // Proceso
        if (c <= 100.0)
        {
            m_d = c * D1;
        }
        else
        {
            m_d = c * D2;
        }
        m_igv = (c - m_d) * IGV;
        p = c - m_d + m_igv;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Monto descuento: " + m_d.ToString(CultureInfo.InvariantCulture));
        Console.WriteLine("Impuesto IGV: " + m_igv.ToString(CultureInfo.InvariantCulture));
        Console.WriteLine("Importe a pagar: " + p.ToString(CultureInfo.InvariantCulture));
    }
}
