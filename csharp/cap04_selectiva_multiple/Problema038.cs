// Problema 038: Validacion de una fecha (con anios bisiestos)
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema038
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Dia: ");
        int dia = int.Parse(Console.ReadLine().Trim());
        Console.Write("Mes: ");
        int mes = int.Parse(Console.ReadLine().Trim());
        Console.Write("Anio: ");
        int anio = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int diaMax = 0;
        switch (mes)
        {
            case 1:
            case 3:
            case 5:
            case 7:
            case 8:
            case 10:
            case 12:
                diaMax = 31;
                break;
            case 4:
            case 6:
            case 9:
            case 11:
                diaMax = 30;
                break;
            case 2:
                if (anio % 4 == 0 && (anio % 100 != 0 || anio % 400 == 0))
                {
                    diaMax = 29;
                }
                else
                {
                    diaMax = 28;
                }
                break;
            default:
                diaMax = 0;
                break;
        }

        string respuesta;
        if ((dia > 0 && dia <= diaMax) && (mes > 0 && mes < 13) && anio > 0)
        {
            respuesta = "CORRECTO";
        }
        else
        {
            respuesta = "INCORRECTO";
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + respuesta);
    }
}
