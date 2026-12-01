// Problema 034: Importe de examen de admision
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema034
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Colegio: ");
        string textoColegio = Console.ReadLine().Trim();
        char colegio = textoColegio.Length > 0 ? char.ToUpperInvariant(textoColegio[0]) : '\0';
        Console.Write("Nivel: ");
        string textoNivel = Console.ReadLine().Trim();
        char nivel = textoNivel.Length > 0 ? char.ToUpperInvariant(textoNivel[0]) : '\0';

        // Proceso
        int montoPagar = 0;
        switch (colegio)
        {
            case 'N':
                switch (nivel)
                {
                    case 'A':
                        montoPagar = 300;
                        break;
                    case 'B':
                        montoPagar = 200;
                        break;
                    case 'C':
                        montoPagar = 100;
                        break;
                    default:
                        montoPagar = 0;
                        break;
                }
                break;
            case 'P':
                switch (nivel)
                {
                    case 'A':
                        montoPagar = 400;
                        break;
                    case 'B':
                        montoPagar = 300;
                        break;
                    case 'C':
                        montoPagar = 200;
                        break;
                    default:
                        montoPagar = 0;
                        break;
                }
                break;
            default:
                montoPagar = 0;
                break;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Monto a pagar: " + montoPagar);
    }
}
