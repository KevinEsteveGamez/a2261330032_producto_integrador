// Problema 054: Validar si un numero pertenece a una base
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema054
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());
        Console.Write("Base: ");
        int baseNum = int.Parse(Console.ReadLine().Trim());

        // Proceso
        bool bandera = true;
        while (numero > 0 && bandera)
        {
            int digito = numero % 10;
            numero = numero / 10;
            if (digito >= baseNum)
            {
                bandera = false;
            }
        }

        string resultado;
        if (bandera)
        {
            resultado = "BASE CORRECTA";
        }
        else
        {
            resultado = "BASE INCORRECTA";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
