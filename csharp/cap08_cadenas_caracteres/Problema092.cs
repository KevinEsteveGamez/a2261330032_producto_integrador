using System;

// Problema 92: Generar codigo a partir de un nombre
// Capitulo 8: Cadenas de caracteres
class Problema092
{
    static void Main(string[] args)
    {
        // Variables
        string n, p, t, u, l, c;

        // Entrada
        Console.Write("Nombre: ");
        n = Console.ReadLine() ?? "";

        // Proceso
        p = n.Length >= 1 ? n.Substring(0, 1) : "";
        t = n.Length >= 3 ? n.Substring(2, 1) : "";
        u = n.Length >= 1 ? n.Substring(n.Length - 1, 1) : "";
        l = n.Length.ToString();
        c = p + t + u + l;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Codigo: " + c);
    }
}
