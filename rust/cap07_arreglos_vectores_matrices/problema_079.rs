// Problema 079: Suma de cada columna de una matriz 4x3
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

    // Proceso: acumular la suma de cada columna
    let mut suma_col0 = 0;
    let mut suma_col1 = 0;
    let mut suma_col2 = 0;
    for i in 0..4 {
        suma_col0 += matriz[i][0];
        suma_col1 += matriz[i][1];
        suma_col2 += matriz[i][2];
    }

    // Salida de resultados
    println!();
    println!("Suma Col. 0: {}", suma_col0);
    println!("Suma Col. 1: {}", suma_col1);
    println!("Suma Col. 2: {}", suma_col2);
}
