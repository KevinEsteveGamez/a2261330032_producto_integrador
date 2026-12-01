using System;

// Problema 89: Determinar si una letra es vocal (usando mayuscula)
// Capitulo 8: Cadenas de caracteres
class Problema089
{
    static void Main(string[] args)
    {
        // Variables
        string entrada, r;
        char l;

        // Entrada
        Console.Write("Letra: ");
        entrada = Console.ReadLine() ?? "";
        l = entrada.Length > 0 ? entrada[0] : ' ';

        // Proceso
        l = char.ToUpper(l);
        if (l == 'A' || l == 'E' || l == 'I' || l == 'O' || l == 'U')
        {
            r = "ES VOCAL";
        }
        else
        {
            r = "NO ES VOCAL";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + r);
    }
}
