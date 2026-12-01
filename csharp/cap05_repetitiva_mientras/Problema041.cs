// Problema 041: Suma de los primeros N numeros naturales (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema041
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int suma = 0;
        int indice = 1;
        while (indice <= numero)
        {
            suma = suma + indice;
            indice = indice + 1;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Suma: " + suma);
    }
}
