// Problema 009: Area de un circulo
// Capitulo 2: Estructura secuencial

use std::io::{self, Write};

fn leer_real(mensaje: &str) -> f64 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<f64>().unwrap()
}

fn main() {
    // Constantes
    const PI: f64 = 3.14159;

    // Entrada
    let r = leer_real("Radio: ");

    // Proceso
    let a = PI * r.powi(2);

    // Salida
    println!();
    println!("Area: {}", a);
}
