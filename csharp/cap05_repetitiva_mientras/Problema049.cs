// Problema 049: Inverso de un numero entero (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema049
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int inverso = 0;
        while (numero > 0)
        {
            int digito = numero % 10;
            numero = numero / 10;
            inverso = inverso * 10 + digito;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Inverso: " + inverso);
    }
}
