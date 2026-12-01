using System;

// Problema 94: Frase sin espacios en blanco
// Capitulo 8: Cadenas de caracteres
class Problema094
{
    static void Main(string[] args)
    {
        // Variables
        string f1, f2, t;
        int i, p;

        // Entrada
        Console.Write("Frase: ");
        f1 = Console.ReadLine() ?? "";

        // Proceso
        p = 0;
        f2 = "";
        for (i = 0; i < f1.Length; i++)
        {
            if (f1[i] == ' ')
            {
                t = f1.Substring(p, i - p);
                p = i + 1;
                f2 = f2 + t;
            }
        }
        t = f1.Substring(p, f1.Length - p);
        f2 = f2 + t;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Frase sin espacios: " + f2);
    }
}
