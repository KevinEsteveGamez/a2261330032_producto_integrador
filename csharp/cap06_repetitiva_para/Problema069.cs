// Problema 069: Cantidad de numeros primos hasta N
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema069
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: contar cuantos numeros primos hay de 2 hasta numero
        int cantidad = 0;
        for (int i = 2; i <= numero; i++)
        {
            bool esPrimo = true;
            for (int j = 2; j <= i / 2; j++)
            {
                if (i % j == 0)
                {
                    esPrimo = false;
                    break;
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
