using System;

// Problema 88: Codigo ASCII de un caracter
// Capitulo 8: Cadenas de caracteres
class Problema088
{
    static void Main(string[] args)
    {
        // Variables
        string entrada;
        char c;
        int a;

        // Entrada
        Console.Write("Caracter: ");
        entrada = Console.ReadLine() ?? "";
        c = entrada.Length > 0 ? entrada[0] : '\0';

        // Proceso
        a = (int)c;

        // Salida
        Console.WriteLine();
        Console.WriteLine("ASCII: " + a);
    }
}
