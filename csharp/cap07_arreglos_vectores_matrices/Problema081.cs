// Problema 081: Busqueda secuencial en una matriz 4x3
// Capitulo 7: Arreglos (vectores y matrices)
using System;

public class Problema081
{
    public static void Main(string[] args)
    {
        int[,] matriz = new int[4, 3];

        // Entrada de datos
        for (int i = 0; i < 4; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                Console.Write("Numero (" + i + "," + j + "): ");
                matriz[i, j] = int.Parse(Console.ReadLine().Trim());
            }
        }
        Console.Write("Numero a buscar: ");
        int numBuscar = int.Parse(Console.ReadLine().Trim());

        // Proceso: busqueda secuencial en matriz 4x3 (posiciones base 0)
        string respuesta = "NO EXISTE";
        int pos1 = -1;
        int pos2 = -1;
        bool encontrado = false;
        for (int i = 0; i < 4 && !encontrado; i++)
        {
            for (int j = 0; j < 3; j++)
            {
                if (matriz[i, j] == numBuscar)
                {
                    respuesta = "SI EXISTE";
                    pos1 = i;
                    pos2 = j;
                    encontrado = true;
                    break;
                }
            }
        }

        // Salida de resultados
        Console.WriteLine();
        Console.WriteLine("Respuesta: " + respuesta);
        Console.WriteLine("Posicion 1era Dim.: " + pos1);
        Console.WriteLine("Posicion 2da Dim.: " + pos2);
    }
}
