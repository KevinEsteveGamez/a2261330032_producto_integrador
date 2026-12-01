// Problema 080: Cantidad de pares e impares en una matriz 3x2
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

    // Proceso: contar elementos pares e impares de la matriz
    let mut cant_pares = 0;
    let mut cant_impares = 0;
    for i in 0..3 {
        for j in 0..2 {
            if matriz[i][j] % 2 == 0 {
                cant_pares += 1;
            } else {
                cant_impares += 1;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Cant. Pares: {}", cant_pares);
    println!("Cant. Impares: {}", cant_impares);
}
