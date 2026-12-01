// Problema 045: Cantidad de digitos de un numero
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema045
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
            numero = numero / 10;
            cantidad = cantidad + 1;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cant. Digitos: " + cantidad);
    }
}
