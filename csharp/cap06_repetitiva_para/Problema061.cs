// Problema 061: Cuadrado mediante suma de impares
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema061
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: N^2 = suma de los primeros N impares (2*i - 1)
        int cuadrado = 0;
        for (int i = 1; i <= numero; i++)
        {
            cuadrado += (2 * i - 1);
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cuadrado: " + cuadrado);
    }
}
