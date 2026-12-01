// Problema 065: Cantidad de positivos y negativos en un rango
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema065
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Num. Inicial: ");
        int numInicial = int.Parse(Console.ReadLine().Trim());
        Console.Write("Num. Final: ");
        int numFinal = int.Parse(Console.ReadLine().Trim());

        // Proceso: contar positivos y negativos en el rango excluyendo 0
        int cantPositivo = 0;
        int cantNegativo = 0;
        for (int i = numInicial; i <= numFinal; i++)
        {
            if (i != 0)
            {
                if (i < 0)
                {
                    cantNegativo++;
                }
                else
                {
                    cantPositivo++;
                }
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cant. Positivo: " + cantPositivo);
        Console.WriteLine("Cant. Negativo: " + cantNegativo);
    }
}
