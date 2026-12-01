// Problema 078: Suma de elementos de una matriz 3x2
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
    let mut matriz = [[0; 2]; 3];

    // Entrada de datos
    for i in 0..3 {
        for j in 0..2 {
            let etiqueta = format!("Numero ({},{}): ", i, j);
            matriz[i][j] = leer_entero(&etiqueta);
        }
    }

    // Proceso: sumar todos los elementos de la matriz 3x2
    let mut suma = 0;
    for i in 0..3 {
        for j in 0..2 {
            suma += matriz[i][j];
        }
    }

    // Salida de resultados
    println!();
    println!("Suma: {}", suma);
}
