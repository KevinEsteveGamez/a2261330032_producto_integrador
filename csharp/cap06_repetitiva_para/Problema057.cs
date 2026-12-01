// Problema 057: Cantidad de enteros en un rango (Para)
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema057
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Num. Inicial: ");
        int numInicial = int.Parse(Console.ReadLine().Trim());
        Console.Write("Num. Final: ");
        int numFinal = int.Parse(Console.ReadLine().Trim());

        // Proceso: contar enteros estrictamente entre numInicial y numFinal
        int cantidad = 0;
        int inicio = numInicial + 1;
        int fin = numFinal - 1;
        for (int i = inicio; i <= fin; i++)
        {
            cantidad++;
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + cantidad);
    }
}
