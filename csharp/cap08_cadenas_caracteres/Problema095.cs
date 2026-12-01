using System;

// Problema 95: Reemplazar espacios en blanco por asteriscos
// Capitulo 8: Cadenas de caracteres
class Problema095
{
    static void Main(string[] args)
    {
        // Variables
        string f1, f2, c;
        int i;

        // Entrada
        Console.Write("Frase: ");
        f1 = Console.ReadLine() ?? "";

        // Proceso
        f2 = "";
        for (i = 0; i < f1.Length; i++)
        {
            c = f1.Substring(i, 1);
            if (c == " ")
            {
                c = "*";
            }
            f2 = f2 + c;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Frase encriptada: " + f2);
    }
}
