// Problema 062: Determinar si un numero es perfecto
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema062
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso: sumar los divisores propios del numero
        int sumaDivisores = 0;
        for (int i = 1; i <= numero / 2; i++)
        {
            if (numero % i == 0)
            {
                sumaDivisores += i;
            }
        }

        string resultado;
        if (numero > 0 && numero == sumaDivisores)
        {
            resultado = "PERFECTO";
        }
        else
        {
            resultado = "NO ES PERFECTO";
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
