// Problema 073: Multiplos de un divisor en un vector de 5 numeros
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema073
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
        Console.Write("Divisor: ");
        int divisor = int.Parse(Console.ReadLine().Trim());

        // Proceso: contar cuantos elementos son multiplos del divisor
        int cantidad = 0;
        if (divisor != 0)
        {
            for (int i = 0; i < numeros.Length; i++)
            {
                if (numeros[i] % divisor == 0)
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
