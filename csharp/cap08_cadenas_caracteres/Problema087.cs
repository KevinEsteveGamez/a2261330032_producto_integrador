using System;

// Problema 87: Nombre y apellido en mayuscula separados por coma
// Capitulo 8: Cadenas de caracteres
class Problema087
{
    static void Main(string[] args)
    {
        // Variables
        string nom, ape, nomApe;

        // Entrada
        Console.Write("Nombre: ");
        nom = Console.ReadLine() ?? "";
        Console.Write("Apellido: ");
        ape = Console.ReadLine() ?? "";

        // Proceso
        nomApe = (nom + ", " + ape).ToUpper();

        // Salida
        Console.WriteLine();
        Console.WriteLine("Nombre y Apellido: " + nomApe);
    }
}
