using System;

// Problema 91: Primeros N caracteres de un nombre
// Capitulo 8: Cadenas de caracteres
class Problema091
{
    static void Main(string[] args)
    {
        // Variables
        string n, r;
        int c, limite;

        // Entrada
        Console.Write("Nombre: ");
        n = Console.ReadLine() ?? "";
        Console.Write("Cantidad: ");
        c = int.Parse((Console.ReadLine() ?? "0").Trim());

        // Proceso
        limite = Math.Min(Math.Max(c, 0), n.Length);
        r = n.Substring(0, limite);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + r);
    }
}
