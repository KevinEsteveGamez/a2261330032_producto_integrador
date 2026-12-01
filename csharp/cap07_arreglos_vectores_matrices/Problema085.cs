// Problema 085: Ordenar todos los elementos de una matriz 3x3
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema085
{
    public static void Main(string[] args)
    {
        int[,] matriz = new int[3, 3];
        int[] vectorAux = new int[9];

        // Entrada de datos
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                Console.Write("Numero (" + i + "," + j + "): ");
                matriz[i, j] = int.Parse(Console.ReadLine().Trim());
            }
        }

        // Proceso: aplanar la matriz 3x3 en un vector de 9 elementos
        int indice = 0;
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                vectorAux[indice] = matriz[i, j];
                indice++;
            }
        }

        // Ordenamiento burbuja sobre el vector auxiliar
        int limiteSup = vectorAux.Length - 1;
        for (int i = 0; i < limiteSup; i++)
        {
            for (int j = 0; j < limiteSup; j++)
            {
                if (vectorAux[j] > vectorAux[j + 1])
                {
                    int temporal = vectorAux[j + 1];
                    vectorAux[j + 1] = vectorAux[j];
                    vectorAux[j] = temporal;
                }
            }
        }

        // Regresar el vector ordenado a la matriz 3x3
        indice = 0;
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                matriz[i, j] = vectorAux[indice];
                indice++;
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Ordenado");
        for (int i = 0; i < 3; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                Console.WriteLine("Numero (" + i + "," + j + "): " + matriz[i, j]);
            }
        }
    }
}
