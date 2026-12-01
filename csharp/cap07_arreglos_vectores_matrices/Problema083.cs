// Problema 083: Numero mayor en una matriz 3x2
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema083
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

        // Proceso: inicializar mayor con el primer elemento y buscar el maximo
        int mayor = matriz[0, 0];
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 2; j++)
            {
                if (matriz[i, j] > mayor)
                {
                    mayor = matriz[i, j];
                }
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Mayor: " + mayor);
    }
}
