// Problema 068: Determinar si un numero es primo (Para)
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema068
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: determinar si el numero es primo
        bool esPrimo = numero >= 2;
        if (esPrimo)
        {
            for (int i = 2; i <= numero / 2; i++)
            {
                if (numero % i == 0)
                {
                    esPrimo = false;
                    break;
                }
            }
        }

        string respuesta = esPrimo ? "ES PRIMO" : "NO ES PRIMO";

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + respuesta);
    }
}
