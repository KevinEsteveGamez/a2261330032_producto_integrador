using System;

// Problema 101: Suma de vector de 5 enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
class Problema101
{
    // Funcion para sumar los elementos de un vector de 5 enteros
    static int Sumar(int[] num)
    {
        int s = 0;
        for (int i = 0; i < 5; i++)
        {
            s = s + num[i];
        }
        return s;
    }

    static void Main(string[] args)
    {
        // Variables y Arreglo
        int[] n = new int[5];
        int s;

        // Entrada
        for (int i = 0; i < 5; i++)
        {
            Console.Write("Numero " + (i + 1) + ": ");
            n[i] = int.Parse((Console.ReadLine() ?? "0").Trim());
        }

        // Proceso
        s = Sumar(n);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Suma: " + s);
    }
}
