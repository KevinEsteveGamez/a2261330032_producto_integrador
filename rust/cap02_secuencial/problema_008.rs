// Problema 008: Interes compuesto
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
    // Entrada
    let c = leer_real("Capital: ");
    let r = leer_real("Tasa de interes: ");
    let t = leer_real("Tiempo: ");

    // Proceso
    let m = (1.0 + r / 100.0).powf(t) * c;
    let i = m - c;

    // Salida
    println!();
    println!("Interes: {:.3}", i);
    println!("Monto: {:.3}", m);
}
