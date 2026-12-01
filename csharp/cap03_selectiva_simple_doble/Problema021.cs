// Problema 021: Tipo de clima segun temperatura
// Capitulo 3: Estructura selectiva simple y doble

using System;

class Problema021
{
    static void Main(string[] args)
    {
        // Variables
        int t;
        string c;

        // Entrada
        Console.Write("Temperatura: ");
        t = int.Parse(Console.ReadLine().Trim());

        // Proceso
        if (t < 10)
        {
            c = "FRIO";
        }
        else
        {
            if (t >= 10 && t <= 20)
            {
                c = "NUBLADO";
            }
            else
            {
                if (t >= 21 && t <= 30)
                {
                    c = "CALOR";
                }
                else
                {
                    c = "TROPICAL";
                }
            }
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Clima: " + c);
    }
}
