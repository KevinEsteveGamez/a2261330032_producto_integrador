// Problema 029: Determinar si una letra es vocal (selectiva multiple)
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema029
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Letra: ");
        string textoLetra = Console.ReadLine().Trim();
        char letra = textoLetra.Length > 0 ? textoLetra[0] : '\0';

        // Proceso
        string resultado;
        if (letra == 'a' || letra == 'A')
        {
            resultado = "ES VOCAL";
        }
        else if (letra == 'e' || letra == 'E')
        {
            resultado = "ES VOCAL";
        }
        else if (letra == 'i' || letra == 'I')
        {
            resultado = "ES VOCAL";
        }
        else if (letra == 'o' || letra == 'O')
        {
            resultado = "ES VOCAL";
        }
        else if (letra == 'u' || letra == 'U')
        {
            resultado = "ES VOCAL";
        }
        else
        {
            resultado = "NO ES VOCAL";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
