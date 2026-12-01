// Problema 059: Cantidad de multiplos de 5 hasta N (Para)
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema059
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: recorrer multiplos de 5 hasta numero con incremento 5
        int cantidad = 0;
        for (int i = 5; i <= numero; i += 5)
        {
            cantidad++;
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + cantidad);
    }
}
