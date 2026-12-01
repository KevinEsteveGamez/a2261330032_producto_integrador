// Problema 043: Cantidad de pares en un rango (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema043
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Num. Inicial: ");
        int numInicial = int.Parse(Console.ReadLine().Trim());
        Console.Write("Num. Final: ");
        int numFinal = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int cantPares = 0;
        int indice = numInicial + 1;
        while (indice < numFinal)
        {
            if (indice % 2 == 0)
            {
                cantPares = cantPares + 1;
            }
            indice = indice + 1;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cant. Pares: " + cantPares);
    }
}
