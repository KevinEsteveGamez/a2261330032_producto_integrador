// Problema 080: Cantidad de pares e impares en una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema080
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

        // Proceso: contar elementos pares e impares de la matriz
        int cantPares = 0;
        int cantImpares = 0;
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                if (matriz[i, j] % 2 == 0)
                {
                    cantPares++;
                }
                else
                {
                    cantImpares++;
                }
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cant. Pares: " + cantPares);
        Console.WriteLine("Cant. Impares: " + cantImpares);
    }
}
