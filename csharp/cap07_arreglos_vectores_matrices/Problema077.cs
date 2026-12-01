// Problema 077: Ordenamiento burbuja de 4 numeros
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema077
{
    public static void Main(string[] args)
    {
        int[] numeros = new int[4];

        // Entrada de datos
        for (int i = 0; i < numeros.Length; i++)
        {
            Console.Write("Numero " + (i + 1) + ": ");
            numeros[i] = int.Parse(Console.ReadLine().Trim());
        }

        // Proceso: ordenamiento por intercambio (metodo burbuja)
        int limiteInf = 0;
        int limiteSup = numeros.Length - 1;
        for (int i = limiteInf; i < limiteSup; i++)
        {
            for (int j = limiteInf; j < limiteSup; j++)
            {
                if (numeros[j] > numeros[j + 1])
                {
                    int temporal = numeros[j];
                    numeros[j] = numeros[j + 1];
                    numeros[j + 1] = temporal;
                }
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Ordenado");
        for (int i = 0; i < numeros.Length; i++)
        {
            Console.WriteLine("Numero " + (i + 1) + ": " + numeros[i]);
        }
    }
}
