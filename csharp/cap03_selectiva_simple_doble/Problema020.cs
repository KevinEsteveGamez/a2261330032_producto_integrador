// Problema 020: Descuento e impuesto en restaurante (3 rangos)
// Capitulo 3: Estructura selectiva simple y doble

using System;
using System.Globalization;

class Problema020
{
    static void Main(string[] args)
    {
        // Constantes
        const double D1 = 0.1;
        const double D2 = 0.2;
        const double D3 = 0.3;
        const double IGV = 0.19;

        // Variables
        double c, m_d, m_igv, p;

        // Entrada
        Console.Write("Consumo: ");
        c = double.Parse(Console.ReadLine().Trim(), CultureInfo.InvariantCulture);

        // Proceso
        if (c > 200.0)
        {
            m_d = c * D3;
        }
        else
        {
            if (c > 100.0)
            {
                m_d = c * D2;
            }
            else
            {
                m_d = c * D1;
            }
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
