// Problema 027: Digito en letras (0 al 9)
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema027
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Numero: ");
        int numero = int.Parse(Console.ReadLine().Trim());

        // Proceso
        string letra;
        switch (numero)
        {
            case 0:
                letra = "CERO";
                break;
            case 1:
                letra = "UNO";
                break;
            case 2:
                letra = "DOS";
                break;
            case 3:
                letra = "TRES";
                break;
            case 4:
                letra = "CUATRO";
                break;
            case 5:
                letra = "CINCO";
                break;
            case 6:
                letra = "SEIS";
                break;
            case 7:
                letra = "SIETE";
                break;
            case 8:
                letra = "OCHO";
                break;
            case 9:
                letra = "NUEVE";
                break;
            default:
                letra = "";
                break;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Letra: " + letra);
    }
}
