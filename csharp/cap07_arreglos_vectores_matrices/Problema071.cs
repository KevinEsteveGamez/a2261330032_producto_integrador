// Problema 071: Suma de 5 numeros en un vector
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema071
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

        // Proceso: sumar los 5 elementos del vector
        int suma = 0;
        for (int i = 0; i < numeros.Length; i++)
        {
            suma += numeros[i];
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Suma: " + suma);
    }
}
