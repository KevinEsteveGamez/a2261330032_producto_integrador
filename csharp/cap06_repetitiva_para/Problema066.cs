// Problema 066: Multiplos de M en un rango
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema066
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Num. Inicial: ");
        int numInicial = int.Parse(Console.ReadLine().Trim());
        Console.Write("Num. Final: ");
        int numFinal = int.Parse(Console.ReadLine().Trim());
        Console.Write("Num. Multiplo: ");
        int numMultiplo = int.Parse(Console.ReadLine().Trim());

        // Proceso: contar multiplos de numMultiplo en el rango
        int cantidad = 0;
        if (numMultiplo != 0)
        {
            for (int i = numInicial; i <= numFinal; i++)
            {
                if (i % numMultiplo == 0)
                {
                    cantidad++;
                }
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + cantidad);
    }
}
