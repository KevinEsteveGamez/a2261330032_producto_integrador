// Problema 082: Suma de dos matrices 2x2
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
    let mut matriz_a = [[0; 2]; 2];
    let mut matriz_b = [[0; 2]; 2];
    let mut matriz_c = [[0; 2]; 2];

    // Entrada de datos de la matriz A
    println!("Arreglo A");
    println!("==========");
    for i in 0..2 {
        for j in 0..2 {
            let etiqueta = format!("Numero ({},{}): ", i, j);
            matriz_a[i][j] = leer_entero(&etiqueta);
        }
    }

    // Entrada de datos de la matriz B
    println!();
    println!("Arreglo B");
    println!("==========");
    for i in 0..2 {
        for j in 0..2 {
            let etiqueta = format!("Numero ({},{}): ", i, j);
            matriz_b[i][j] = leer_entero(&etiqueta);
        }
    }

    // Proceso: sumar matriz A y matriz B en matriz C
    for i in 0..2 {
        for j in 0..2 {
            matriz_c[i][j] = matriz_a[i][j] + matriz_b[i][j];
        }
    }

    // Salida de resultados
    println!();
    println!("Arreglo C");
    println!("==========");
    for i in 0..2 {
        for j in 0..2 {
            println!("Numero ({},{}): {}", i, j, matriz_c[i][j]);
        }
    }
}
