// Problema 063: Numeros amigos (Para)
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema063
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Numero 1: ");
        int numero1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 2: ");
        int numero2 = int.Parse(Console.ReadLine().Trim());

        // Proceso: calcular la suma de divisores propios de cada numero
        int suma1 = 0;
        int suma2 = 0;

        for (int i = 1; i <= numero1 / 2; i++)
        {
            if (numero1 % i == 0)
            {
                suma1 += i;
            }
        }

        for (int i = 1; i <= numero2 / 2; i++)
        {
            if (numero2 % i == 0)
            {
                suma2 += i;
            }
        }

        string resultado;
        if (numero1 == suma2 && numero2 == suma1)
        {
            resultado = "SON AMIGOS";
        }
        else
        {
            resultado = "NO SON AMIGOS";
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
