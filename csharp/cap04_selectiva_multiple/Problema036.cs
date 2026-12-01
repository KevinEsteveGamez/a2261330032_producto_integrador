// Problema 036: Precio por calidad y producto
// Capitulo 4: Estructura selectiva multiple

using System;

class Problema036
{
    static void Main(string[] args)
    {
        // Entrada
        Console.Write("Calidad: ");
        int calidad = int.Parse(Console.ReadLine().Trim());
        Console.Write("Producto: ");
        int producto = int.Parse(Console.ReadLine().Trim());

        // Proceso
        int precio = 0;
        switch (calidad)
        {
            case 1:
                switch (producto)
                {
                    case 1:
                        precio = 5000;
                        break;
                    case 2:
                        precio = 4500;
                        break;
                    case 3:
                        precio = 4000;
                        break;
                    default:
                        precio = 0;
                        break;
                }
                break;
            case 2:
                switch (producto)
                {
                    case 1:
                        precio = 4500;
                        break;
                    case 2:
                        precio = 4000;
                        break;
                    case 3:
                        precio = 3500;
                        break;
                    default:
                        precio = 0;
                        break;
                }
                break;
            case 3:
                switch (producto)
                {
                    case 1:
                        precio = 4000;
                        break;
                    case 2:
                        precio = 3500;
                        break;
                    case 3:
                        precio = 3000;
                        break;
                    default:
                        precio = 0;
                        break;
                }
                break;
            default:
                precio = 0;
                break;
        }

        // Salida
        Console.WriteLine();
        Console.WriteLine("Precio: " + precio);
    }
}
