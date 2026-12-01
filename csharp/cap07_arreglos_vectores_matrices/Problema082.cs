// Problema 082: Suma de dos matrices 2x2
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema082
{
    public static void Main(string[] args)
    {
        int[,] matrizA = new int[2, 2];
        int[,] matrizB = new int[2, 2];
        int[,] matrizC = new int[2, 2];

        // Entrada de datos de la matriz A
        Console.WriteLine("Arreglo A");
        Console.WriteLine("==========");
        for (int i = 0; i < 2; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                Console.Write("Numero (" + i + "," + j + "): ");
                matrizA[i, j] = int.Parse(Console.ReadLine().Trim());
            }
        }

        // Entrada de datos de la matriz B
        Console.WriteLine();
        Console.WriteLine("Arreglo B");
        Console.WriteLine("==========");
        for (int i = 0; i < 2; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                Console.Write("Numero (" + i + "," + j + "): ");
                matrizB[i, j] = int.Parse(Console.ReadLine().Trim());
            }
        }

        // Proceso: sumar matriz A y matriz B en matriz C
        for (int i = 0; i < 2; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                matrizC[i, j] = matrizA[i, j] + matrizB[i, j];
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Arreglo C");
        Console.WriteLine("==========");
        for (int i = 0; i < 2; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                Console.WriteLine("Numero (" + i + "," + j + "): " + matrizC[i, j]);
            }
        }
    }
}
