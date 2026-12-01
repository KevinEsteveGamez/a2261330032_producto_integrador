// Problema 053: Determinar si un numero es primo (Mientras)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema053
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        bool bandera = true;
        if (numero < 2)
        {
            bandera = false;
        }

        int indice = 2;
        while (indice <= numero / 2 && bandera)
        {
            if (numero % indice == 0)
            {
                bandera = false;
            }
            indice = indice + 1;
        }

        string respuesta;
        if (bandera)
        {
            respuesta = "ES PRIMO";
        }
        else
        {
            respuesta = "NO ES PRIMO";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + respuesta);
    }
}
