// Problema 047: Digito mayor de un numero
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema047
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int mayor = 0;
        while (numero > 0)
        {
            int digito = numero % 10;
            if (digito > mayor)
            {
                mayor = digito;
            }
            numero = numero / 10;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Digito mayor: " + mayor);
    }
}
