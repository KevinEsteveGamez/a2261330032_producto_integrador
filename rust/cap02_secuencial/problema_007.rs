// Problema 007: Suma de los N primeros numeros enteros positivos
// Capitulo 2: Estructura secuencial

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i32>().unwrap()
}

fn main() {
    // Entrada
    let n = leer_entero("Numero: ");

    // Proceso
    let s = (n * (n + 1)) / 2;

    // Salida
    println!();
    println!("Suma: {}", s);
}
