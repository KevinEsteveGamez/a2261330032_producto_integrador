// Problema 026: Estacion del anio por numero (1 a 4)
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema026
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        string estacion;
        switch (numero)
        {
            case 1:
                estacion = "VERANO";
                break;
            case 2:
                estacion = "OTONO";
                break;
            case 3:
                estacion = "INVIERNO";
                break;
            case 4:
                estacion = "PRIMAVERA";
                break;
            default:
                estacion = "";
                break;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Estacion: " + estacion);
    }
}
