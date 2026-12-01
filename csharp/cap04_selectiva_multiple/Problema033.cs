// Problema 033: Facultad de ingreso segun puntaje
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema033
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Puntaje: ");
        int puntaje = int.Parse(Console.ReadLine().Trim());

        // Proceso
        string facultad;
        if (puntaje >= 70 && puntaje <= 79)
        {
            facultad = "CIENCIAS";
        }
        else if (puntaje >= 80 && puntaje <= 89)
        {
            facultad = "INDUSTRIAL";
        }
        else if (puntaje >= 90 && puntaje <= 99)
        {
            facultad = "ELECTRONICA";
        }
        else if (puntaje >= 100)
        {
            facultad = "SISTEMAS";
        }
        else
        {
            facultad = "NINGUNA";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Facultad: " + facultad);
    }
}
