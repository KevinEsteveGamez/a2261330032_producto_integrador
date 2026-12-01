// Problema 074: Cantidad de numeros primos en un vector
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema074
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

        // Proceso: contar cuantos elementos del vector son primos
        int cantidad = 0;
        for (int i = 0; i < numeros.Length; i++)
        {
            bool esPrimo = numeros[i] >= 2;
            if (esPrimo)
            {
                for (int j = 2; j <= numeros[i] / 2; j++)
                {
                    if (numeros[i] % j == 0)
                    {
                        esPrimo = false;
                        break;
                    }
                }
            }
            if (esPrimo)
            {
                cantidad++;
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + cantidad);
    }
}
