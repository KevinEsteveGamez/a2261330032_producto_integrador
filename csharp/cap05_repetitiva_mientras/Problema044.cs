// Problema 044: Cantidad de multiplos de 5 hasta N (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema044
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int cantidad = 0;
        int indice = 1;
        while (indice <= numero)
        {
            if (indice % 5 == 0)
            {
                cantidad = cantidad + 1;
            }
            indice = indice + 1;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cantidad: " + cantidad);
    }
}
