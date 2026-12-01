// Problema 051: Cociente y residuo por restas sucesivas
// Capitulo 5: Estructura repetitiva Mientras

using System;

class Problema051
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numerador: ");
        int numerador = int.Parse(Console.ReadLine().Trim());
        Console.Write("Denominador: ");
        int denominador = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int cociente = 0;
        int residuo = numerador;
        while (residuo >= denominador)
        {
            residuo = residuo - denominador;
            cociente = cociente + 1;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cociente: " + cociente);
        Console.WriteLine("Residuo: " + residuo);
    }
}
