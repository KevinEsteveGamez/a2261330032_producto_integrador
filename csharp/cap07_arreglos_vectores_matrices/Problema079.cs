// Problema 079: Suma de cada columna de una matriz 4x3
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema079
{
    public static void Main(string[] args)
    {
        int[,] matriz = new int[4, 3];

        // Entrada de datos
        for (int i = 0; i < 4; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                Console.Write("Numero (" + i + "," + j + "): ");
                matriz[i, j] = int.Parse(Console.ReadLine().Trim());
            }
        }

        // Proceso: acumular la suma de cada columna
        int sumaCol0 = 0;
        int sumaCol1 = 0;
        int sumaCol2 = 0;
        for (int i = 0; i < 4; i++)
        {
            sumaCol0 += matriz[i, 0];
            sumaCol1 += matriz[i, 1];
            sumaCol2 += matriz[i, 2];
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Suma Col. 0: " + sumaCol0);
        Console.WriteLine("Suma Col. 1: " + sumaCol1);
        Console.WriteLine("Suma Col. 2: " + sumaCol2);
    }
}
