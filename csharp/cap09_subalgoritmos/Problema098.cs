using System;

// Problema 98: Par o impar con procedimiento ParImpar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
class Problema098
{
    // Procedimiento con parametro de salida por referencia
    static void ParImpar(int num, out string res)
    {
        if (num % 2 == 0)
        {
            res = "PAR";
        }
        else
        {
            res = "IMPAR";
        }
    }

    static void Main(string[] args)
    {
        // Variables
        int n;
        string r;

        // Entrada
        Console.Write("Numero: ");
        n = int.Parse((Console.ReadLine() ?? "0").Trim());

        // Proceso
        ParImpar(n, out r);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + r);
    }
}
