// Problema 056: Suma de los primeros N numeros naturales (Para)
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema056
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: acumular la suma de 1 hasta numero usando for
        int suma = 0;
        for (int i = 1; i <= numero; i++)
        {
            suma += i;
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Suma: " + suma);
    }
}
