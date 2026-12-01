// Problema 052: Numero capicua
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema052
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int inverso = 0;
        int temporal = numero;
        while (temporal > 0)
        {
            int digito = temporal % 10;
            temporal = temporal / 10;
            inverso = inverso * 10 + digito;
        }

        string resultado;
        if (numero == inverso)
        {
            resultado = "ES CAPICUA";
        }
        else
        {
            resultado = "NO ES CAPICUA";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
