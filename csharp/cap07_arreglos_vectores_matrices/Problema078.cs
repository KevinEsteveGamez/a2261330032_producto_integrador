// Problema 078: Suma de elementos de una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema078
{
    public static void Main(string[] args)
    {
        int[,] matriz = new int[3, 2];

        // Entrada de datos
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                Console.Write("Numero (" + i + "," + j + "): ");
                matriz[i, j] = int.Parse(Console.ReadLine().Trim());
            }
        }

        // Proceso: sumar todos los elementos de la matriz 3x2
        int suma = 0;
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                suma += matriz[i, j];
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Suma: " + suma);
    }
}
