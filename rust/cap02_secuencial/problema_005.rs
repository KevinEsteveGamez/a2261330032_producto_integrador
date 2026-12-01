// Problema 005: Radicacion de raiz n-esima de a
// Capitulo 2: Estructura secuencial

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i64 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i64>().unwrap()
}

fn main() {
    // Entrada
    let a = leer_entero("a: ");
    let n = leer_entero("n: ");

    // Proceso
    let r = (a as f64).powf(1.0 / (n as f64)).round() as i64;

    // Salida
    println!();
    println!("Radicacion: {}", r);
}
