// Problema 084: Ordenar cada columna de una matriz 3x2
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

    // Proceso: ordenar cada columna mediante metodo burbuja
    let limite_sup = 2;
    for _ in 0..limite_sup {
        for j in 0..limite_sup {
            if matriz[j][0] > matriz[j + 1][0] {
                let temporal = matriz[j][0];
                matriz[j][0] = matriz[j + 1][0];
                matriz[j + 1][0] = temporal;
            }
            if matriz[j][1] > matriz[j + 1][1] {
                let temporal = matriz[j][1];
                matriz[j][1] = matriz[j + 1][1];
                matriz[j + 1][1] = temporal;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Ordenado por columnas");
    for i in 0..3 {
        for j in 0..2 {
            println!("Numero ({},{}): {}", i, j, matriz[i][j]);
        }
    }
}
