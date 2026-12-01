// Problema 028: Calculadora aritmetica basica (+, -, *, /)
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema028
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Operacion: ");
        string textoOperacion = Console.ReadLine().Trim();
        char operacion = textoOperacion.Length > 0 ? textoOperacion[0] : '\0';
        Console.Write("Numero 1: ");
        int numero1 = int.Parse(Console.ReadLine().Trim());
        Console.Write("Numero 2: ");
        int numero2 = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int resultado;
        switch (operacion)
        {
            case '+':
                resultado = numero1 + numero2;
                break;
            case '-':
                resultado = numero1 - numero2;
                break;
            case '*':
                resultado = numero1 * numero2;
                break;
            case '/':
                if (numero2 != 0)
                {
                    resultado = numero1 / numero2;
                }
                else
                {
                    resultado = 0;
                }
                break;
            default:
                resultado = 0;
                break;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Resultado: " + resultado);
    }
}
