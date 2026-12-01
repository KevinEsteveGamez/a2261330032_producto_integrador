// Problema 046: Cantidad de digitos pares de un numero
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema046
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int cantidad = 0;
        while (numero > 0)
        {
            int digito = numero % 10;
            if (digito % 2 == 0)
            {
                cantidad = cantidad + 1;
            }
            numero = numero / 10;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cant. Digito pares: " + cantidad);
    }
}
