using System;

// Problema 102: Ordenar vector de 4 enteros con procedimiento Ordenar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
class Problema102
{
    // Procedimiento de ordenamiento burbuja sobre arreglo de 4 enteros
    static void Ordenar(int[] num)
    {
        int tmp;
        int li = 0;
        int ls = 3;
        for (int i = li; i <= ls - 1; i++)
        {
            for (int j = li; j <= ls - 1; j++)
            {
                if (num[j] > num[j + 1])
                {
                    tmp = num[j];
                    num[j] = num[j + 1];
                    num[j + 1] = tmp;
                }
            }
        }
    }

    static void Main(string[] args)
    {
        // Variables y Arreglo
        int[] n = new int[4];

        // Entrada
        for (int i = 0; i < 4; i++)
        {
            Console.Write("Numero " + (i + 1) + ": ");
            n[i] = int.Parse((Console.ReadLine() ?? "0").Trim());
        }

        // Proceso
        Ordenar(n);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Ordenado");
        for (int i = 0; i < 4; i++)
        {
            Console.WriteLine("Numero " + (i + 1) + ": " + n[i]);
        }
    }
}
