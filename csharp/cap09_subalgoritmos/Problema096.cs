using System;

// Problema 96: Suma de dos enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
class Problema096
{
    // Funcion para sumar dos enteros
    static int Sumar(int num1, int num2)
    {
        int s = num1 + num2;
        return s;
    }

    static void Main(string[] args)
    {
        // Variables
        int n1, n2, s;

        // Entrada
        Console.Write("Numero 1: ");
        n1 = int.Parse((Console.ReadLine() ?? "0").Trim());
        Console.Write("Numero 2: ");
        n2 = int.Parse((Console.ReadLine() ?? "0").Trim());

        // Proceso
        s = Sumar(n1, n2);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Suma: " + s);
    }
}
