// Problema 006: Inverso de un numero de 5 digitos
// Capitulo 2: Estructura secuencial

using System;

class Problema006
{
    static void Main(string[] args)
    {
        // Variables
        long n, ni, r;

        // Entrada
        Console.Write("Numero: ");
        n = long.Parse(Console.ReadLine().Trim());

        // Proceso (4 divisiones sucesivas entre 10)
        r = n % 10;
        n = n / 10;
        ni = r * 10;

        r = n % 10;
        n = n / 10;
        ni = (ni + r) * 10;

        r = n % 10;
        n = n / 10;
        ni = (ni + r) * 10;

        r = n % 10;
        n = n / 10;
        ni = (ni + r) * 10;

        ni = ni + n;

        // Salida
        Console.WriteLine();
        Console.WriteLine("Inverso: " + ni);
    }
}
