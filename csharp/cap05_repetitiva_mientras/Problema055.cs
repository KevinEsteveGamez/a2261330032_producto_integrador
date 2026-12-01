// Problema 055: Conversion de base 10 a otra base menor que 10
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema055
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero Base 10: ");
        long numero = long.Parse(Console.ReadLine().Trim());
        Console.Write("Convertir a base: ");
        long baseDestino = long.Parse(Console.ReadLine().Trim());

        // Proceso
        long resultado = 0;
        long factor = 1;
        while (numero > 0)
        {
            long digito = numero % baseDestino;
            numero = numero / baseDestino;
            resultado = resultado + digito * factor;
            factor = factor * 10;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
