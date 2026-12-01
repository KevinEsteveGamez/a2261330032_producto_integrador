// Problema 072: Numero mayor en un vector de 5 elementos
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema072
{
    public static void Main(string[] args)
    {
        int[] numeros = new int[5];

        // Entrada de datos
        for (int i = 0; i < numeros.Length; i++)
        {
            Console.Write("Numero " + (i + 1) + ": ");
            numeros[i] = int.Parse(Console.ReadLine().Trim());
        }

        // Proceso: inicializar mayor con el primer elemento del vector
        int mayor = numeros[0];
        for (int i = 0; i < numeros.Length; i++)
        {
            if (numeros[i] > mayor)
            {
                mayor = numeros[i];
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Mayor: " + mayor);
    }
}
