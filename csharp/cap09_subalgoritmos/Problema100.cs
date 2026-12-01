using System;

// Problema 100: Factorial con funcion Factorial
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
class Problema100
{
    // Funcion para calcular el factorial de un numero entero
    static long Factorial(int num)
    {
        long f = 1;
        for (int i = 1; i <= num; i++)
        {
            f = f * i;
        }
        return f;
    }

    static void Main(string[] args)
    {
        // Variables
        int n;
        long f;

        // Entrada
        Console.Write("Numero: ");
        n = int.Parse((Console.ReadLine() ?? "0").Trim());

        // Proceso
        f = Factorial(n);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Factorial: " + f);
    }
}
