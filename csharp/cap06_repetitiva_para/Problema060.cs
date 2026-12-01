// Problema 060: Suma de pares e impares hasta N
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema060
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: sumar impares y pares hasta numero
        int sumaPares = 0;
        int sumaImpares = 0;
        for (int i = 1; i <= numero; i += 2)
        {
            sumaImpares += i;
        }
        for (int i = 2; i <= numero; i += 2)
        {
            sumaPares += i;
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Suma pares: " + sumaPares);
        Console.WriteLine("Suma impares: " + sumaImpares);
    }
}
