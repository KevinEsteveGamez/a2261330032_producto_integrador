using System;

// Problema 90: Clasificar caracter (letra, numero o simbolo)
// Capitulo 8: Cadenas de caracteres
class Problema090
{
    static void Main(string[] args)
    {
        // Variables
        string entrada, r;
        char c;
        int a;

        // Entrada
        Console.Write("Caracter: ");
        entrada = Console.ReadLine() ?? "";
        c = entrada.Length > 0 ? char.ToUpper(entrada[0]) : '\0';

        // Proceso
        a = (int)c;
        if (a >= 48 && a <= 57)
        {
            r = "ES NUMERO";
        }
        else if (a >= 65 && a <= 90)
        {
            r = "ES LETRA";
        }
        else
        {
            r = "ES SIMBOLO";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + r);
    }
}
