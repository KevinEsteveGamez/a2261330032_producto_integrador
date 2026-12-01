// Problema 058: Cantidad de pares en un rango (Para)
// Capitulo 6: Estructura repetitiva Para
using System;

public class Problema058
{
    public static void Main(string[] args)
    {
        // Entrada de datos
        Console.Write("Num. Inicial: ");
        int numInicial = int.Parse(Console.ReadLine().Trim());
        Console.Write("Num. Final: ");
        int numFinal = int.Parse(Console.ReadLine().Trim());

        // Proceso: contar numeros pares estrictamente entre numInicial y numFinal
        int cantPares = 0;
        int inicio = numInicial + 1;
        int fin = numFinal - 1;
        for (int i = inicio; i <= fin; i++)
        {
            if (i % 2 == 0)
            {
                cantPares++;
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Cant. Pares: " + cantPares);
    }
}
