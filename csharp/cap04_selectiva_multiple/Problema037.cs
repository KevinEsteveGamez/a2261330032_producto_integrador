// Problema 037: Puntaje en el lanzamiento de tres dados
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema037
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Dado 1: ");
        int dado1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Dado 2: ");
        int dado2 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Dado 3: ");
        int dado3 = int.Parse(Console.ReadLine().Trim());

        // Proceso
        string premio;
        if (dado1 == 6 && dado2 == 6 && dado3 == 6)
        {
            premio = "ORO";
        }
        else if ((dado1 == 6 && dado2 == 6) || (dado1 == 6 && dado3 == 6) || (dado2 == 6 && dado3 == 6))
        {
            premio = "PLATA";
        }
        else if (dado1 == 6 || dado2 == 6 || dado3 == 6)
        {
            premio = "BRONCE";
        }
        else
        {
            premio = "PERDIO";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Premio: " + premio);
    }
}
