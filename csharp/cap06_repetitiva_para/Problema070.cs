// Problema 070: Multiplo antecesor de un numero
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema070
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());
        Console.Write("Divisor: ");
        int divisor = int.Parse(Console.ReadLine().Trim());

        // Proceso: recorrer en orden descendente desde numero-1 hasta 1
        int respuesta = 0;
        if (divisor != 0)
        {
            for (int i = numero - 1; i >= 1; i--)
            {
                if (i % divisor == 0)
                {
                    respuesta = i;
                    break;
                }
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + respuesta);
    }
}
