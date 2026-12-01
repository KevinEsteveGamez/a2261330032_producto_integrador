using System;

// Problema 97: Mayor de dos enteros con funcion Mayor
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
class Problema097
{
    // Funcion para determinar el mayor de dos enteros
    static int Mayor(int n1, int n2)
    {
        int m = 0;
        if (n1 > n2)
        {
            m = n1;
        }
        if (n2 > n1)
        {
            m = n2;
        }
        return m;
    }

    static void Main(string[] args)
    {
        // Variables
        int n1, n2, m;

        // Entrada
        Console.Write("Numero 1: ");
        n1 = int.Parse((Console.ReadLine() ?? "0").Trim());
        Console.Write("Numero 2: ");
        n2 = int.Parse((Console.ReadLine() ?? "0").Trim());

        // Proceso
        m = Mayor(n1, n2);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Mayor: " + m);
    }
}
