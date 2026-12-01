// Problema 042: Cantidad de enteros en un rango (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema042
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Num. Inicial: ");
        int numInicial = int.Parse(Console.ReadLine().Trim());
        Console.Write("Num. Final: ");
        int numFinal = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int cantidad = 0;
        int indice = numInicial + 1;
        while (indice < numFinal)
        {
            cantidad = cantidad + 1;
            indice = indice + 1;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + cantidad);
    }
}
