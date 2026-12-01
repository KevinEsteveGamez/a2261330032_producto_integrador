// Problema 076: Elementos comunes entre dos vectores A y B
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema076
{
    public static void Main(string[] args)
    {
        int[] arregloA = new int[4];
        int[] arregloB = new int[4];

        // Entrada de datos del arreglo A
        Console.WriteLine("Arreglo A");
        Console.WriteLine("==========");
        for (int i = 0; i < arregloA.Length; i++)
        {
            Console.Write("Numero " + (i + 1) + ": ");
            arregloA[i] = int.Parse(Console.ReadLine().Trim());
        }

        // Entrada de datos del arreglo B
        Console.WriteLine();
        Console.WriteLine("Arreglo B");
        Console.WriteLine("==========");
        for (int i = 0; i < arregloB.Length; i++)
        {
            Console.Write("Numero " + (i + 1) + ": ");
            arregloB[i] = int.Parse(Console.ReadLine().Trim());
        }

        // Proceso: contar cuantos elementos de A se encuentran en B
        int cantidad = 0;
        for (int i = 0; i < arregloA.Length; i++)
        {
            for (int j = 0; j < arregloB.Length; j++)
            {
                if (arregloA[i] == arregloB[j])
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
