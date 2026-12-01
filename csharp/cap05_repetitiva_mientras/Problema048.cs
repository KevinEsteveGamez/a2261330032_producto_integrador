// Problema 048: Numeros amigos (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema048
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero 1: ");
        int numero1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 2: ");
        int numero2 = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int suma1 = 0;
        int indice = 1;
        while (indice <= numero1 / 2)
        {
            if (numero1 % indice == 0)
            {
                suma1 = suma1 + indice;
            }
            indice = indice + 1;
        }

        int suma2 = 0;
        indice = 1;
        while (indice <= numero2 / 2)
        {
            if (numero2 % indice == 0)
            {
                suma2 = suma2 + indice;
            }
            indice = indice + 1;
        }

        string resultado;
        if (numero1 == suma2 && numero2 == suma1)
        {
            resultado = "SON AMIGOS";
        }
        else
        {
            resultado = "NO SON AMIGOS";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
