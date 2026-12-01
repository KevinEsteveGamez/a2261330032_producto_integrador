// Problema 025: Hora del siguiente segundo
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema025
{
    static void Main(string[] args)
    {
        // Variables
        int h, m, s;

        // Entrada
        Console.Write("Hora: ");
        h = int.Parse(Console.ReadLine().Trim());
        Console.Write("Minuto: ");
        m = int.Parse(Console.ReadLine().Trim());
        Console.Write("Segundo: ");
        s = int.Parse(Console.ReadLine().Trim());

        // Proceso
        s = s + 1;
        if (s == 60)
        {
            s = 0;
            m = m + 1;
            if (m == 60)
            {
                m = 0;
                h = h + 1;
                if (h == 24)
                {
                    h = 0;
                }
            }
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Hora: " + h);
        Console.WriteLine("Minuto: " + m);
        Console.WriteLine("Segundo: " + s);
    }
}
