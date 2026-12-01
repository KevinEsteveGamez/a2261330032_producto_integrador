// Problema 004: Potencia de a elevado a n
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
    let p = a.pow(n as u32);

    // Salida
    println!();
    println!("Potencia: {}", p);
}
