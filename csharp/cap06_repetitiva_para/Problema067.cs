// Problema 067: Factorial de un numero (Para)
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema067
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: calcular el factorial 1 * 2 * ... * numero
        long factorial = 1;
        for (int i = 1; i <= numero; i++)
        {
            factorial *= i;
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Factorial: " + factorial);
    }
}
