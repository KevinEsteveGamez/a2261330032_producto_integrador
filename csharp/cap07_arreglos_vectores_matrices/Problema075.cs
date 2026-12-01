// Problema 075: Busqueda secuencial en un vector de 7 numeros
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema075
{
    public static void Main(string[] args)
    {
        int[] numeros = new int[7];

        // Entrada de datos
        for (int i = 0; i < numeros.Length; i++)
        {
            Console.Write("Numero " + (i + 1) + ": ");
            numeros[i] = int.Parse(Console.ReadLine().Trim());
        }
        Console.Write("Numero a buscar: ");
        int numBuscar = int.Parse(Console.ReadLine().Trim());

        // Proceso: busqueda secuencial en el vector (posicion base 0)
        string respuesta = "NO EXISTE";
        int posicion = -1;
        for (int i = 0; i < numeros.Length; i++)
        {
            if (numeros[i] == numBuscar)
            {
                respuesta = "EXISTE";
                posicion = i;
                break;
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + respuesta);
        Console.WriteLine("Posicion: " + posicion);
    }
}
