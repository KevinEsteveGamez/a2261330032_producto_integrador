// Problema 030: Estacion del anio segun numero de mes
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema030
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Mes: ");
        int mes = int.Parse(Console.ReadLine().Trim());

        // Proceso
        string estacion;
        switch (mes)
        {
            case 1:
            case 2:
            case 3:
                estacion = "VERANO";
                break;
            case 4:
            case 5:
            case 6:
                estacion = "OTONO";
                break;
            case 7:
            case 8:
            case 9:
                estacion = "INVIERNO";
                break;
            case 10:
            case 11:
            case 12:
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
