using System;

// Problema 86: Cantidad de caracteres de un nombre
// Capitulo 8: Cadenas de caracteres
class Problema086
{
    static void Main(string[] args)
    {
        // Variables
        string nom;
        int can;

        // Entrada
        Console.Write("Nombre: ");
        nom = Console.ReadLine() ?? "";

        // Proceso
        can = nom.Length;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + can);
    }
}
