// Problema 050: Numero cubo perfecto (Armstrong)
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema050
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int suma = 0;
        int temporal = numero;
        while (temporal > 0)
        {
            int digito = temporal % 10;
            temporal = temporal / 10;
            suma = suma + (digito * digito * digito);
        }

        string resultado;
        if (numero == suma)
        {
            resultado = "CUBO PERFECTO";
        }
        else
        {
            resultado = "NO ES CUBO PERFECTO";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
