using System;

// Problema 93: Contar repeticiones de una letra en una frase
// Capitulo 8: Cadenas de caracteres
class Problema093
{
    static void Main(string[] args)
    {
        // Variables
        string f, l, letraMayus;
        int c, i;

        // Entrada
        Console.Write("Frase: ");
        f = Console.ReadLine() ?? "";
        Console.Write("Letra: ");
        l = Console.ReadLine() ?? "";

        // Proceso
        letraMayus = l.Length > 0 ? l.Substring(0, 1).ToUpper() : "";
        c = 0;
        for (i = 0; i < f.Length; i++)
        {
            if (f.Substring(i, 1).ToUpper() == letraMayus)
            {
                c = c + 1;
            }
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + c);
    }
}
