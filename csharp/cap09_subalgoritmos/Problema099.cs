using System;

// Problema 99: Cantidad de digitos con funcion CantidadDigitos
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)
class Problema099
{
    // Funcion para contar los digitos de un numero entero positivo
    static int CantidadDigitos(int num)
    {
        int c = 0;
        while (num > 0)
        {
            num = num / 10;
            c = c + 1;
        }
        return c;
    }

    static void Main(string[] args)
    {
        // Variables
        int n, c;

        // Entrada
        Console.Write("Numero: ");
        n = int.Parse((Console.ReadLine() ?? "0").Trim());

        // Proceso
        c = CantidadDigitos(n);

        // Salida
        Console.WriteLine();
        Console.WriteLine("Cant. Digitos: " + c);
    }
}
