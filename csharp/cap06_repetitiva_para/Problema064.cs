// Problema 064: Suma de serie de fracciones i/(i+1)
// Capitulo 6: Estructura repetitiva Para
using System;
using System.Globalization;

public class Problema064
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: acumular la serie 1/2 + 2/3 + ... + (numero-1)/numero
        double suma = 0.0;
        for (int i = 1; i <= numero - 1; i++)
        {
            suma += (double)i / (i + 1);
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Suma: " + suma.ToString("F6", CultureInfo.InvariantCulture));
    }
}
