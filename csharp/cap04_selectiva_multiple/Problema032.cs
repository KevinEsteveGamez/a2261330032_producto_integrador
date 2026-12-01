// Problema 032: Estacion del anio segun dia y mes
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema032
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Dia: ");
        int dia = int.Parse(Console.ReadLine().Trim());
        Console.Write("Mes: ");
        int mes = int.Parse(Console.ReadLine().Trim());

        // Proceso
        string estacion = "";
        switch (mes)
        {
            case 1:
            case 2:
            case 3:
                estacion = "VERANO";
                if (mes == 3 && dia > 20)
                {
                    estacion = "OTONO";
                }
                break;
            case 4:
            case 5:
            case 6:
                estacion = "OTONO";
                if (mes == 6 && dia > 21)
                {
                    estacion = "INVIERNO";
                }
                break;
            case 7:
            case 8:
            case 9:
                estacion = "INVIERNO";
                if (mes == 9 && dia > 22)
                {
                    estacion = "PRIMAVERA";
                }
                break;
            case 10:
            case 11:
            case 12:
                estacion = "PRIMAVERA";
                if (mes == 12 && dia > 20)
                {
                    estacion = "VERANO";
                }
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
