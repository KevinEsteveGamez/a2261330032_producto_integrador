// Problema 081: Busqueda secuencial en una matriz 4x3
// Capitulo 7: Arreglos (vectores y matrices)
use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut entrada = String::new();
    io::stdin()
        .read_line(&mut entrada)
        .expect("Error al leer entrada");
    entrada
        .trim()
        .parse::<i32>()
        .expect("Debe ingresar un numero entero valido")
}

fn main() {
    let mut matriz = [[0; 3]; 4];

    // Entrada de datos
    for i in 0..4 {
        for j in 0..3 {
            let etiqueta = format!("Numero ({},{}): ", i, j);
            matriz[i][j] = leer_entero(&etiqueta);
        }
    }
    let num_buscar = leer_entero("Numero a buscar: ");

    // Proceso: busqueda secuencial en matriz 4x3 (posiciones base 0)
    let mut respuesta = "NO EXISTE";
    let mut pos1: i32 = -1;
    let mut pos2: i32 = -1;
    'busqueda: for i in 0..4 {
        for j in 0..3 {
            if matriz[i][j] == num_buscar {
                respuesta = "SI EXISTE";
                pos1 = i as i32;
                pos2 = j as i32;
                break 'busqueda;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Respuesta: {}", respuesta);
    println!("Posicion 1era Dim.: {}", pos1);
    println!("Posicion 2da Dim.: {}", pos2);
}
