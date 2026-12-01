// Problema 031: Categoria de un alumno segun promedio
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema031
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Promedio: ");
        int promedio = int.Parse(Console.ReadLine().Trim());

        // Proceso
        string categoria = "";
        if (promedio >= 0 && promedio <= 5)
        {
            categoria = "PESIMO";
        }
        else if (promedio >= 6 && promedio <= 10)
        {
            categoria = "MALO";
        }
        else if (promedio >= 11 && promedio <= 14)
        {
            categoria = "REGULAR";
        }
        else if (promedio >= 15 && promedio <= 17)
        {
            categoria = "BUENO";
        }
        else if (promedio >= 18 && promedio <= 20)
        {
            categoria = "EXCELENTE";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Categoria: " + categoria);
    }
}
