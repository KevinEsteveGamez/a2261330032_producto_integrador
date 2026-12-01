// Problema 024: Ecuacion de segundo grado (raices reales)
// Capitulo 3: Estructura selectiva simple y doble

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
    let a = leer_real("a: ");
    let b = leer_real("b: ");
    let c = leer_real("c: ");

    // Proceso
    let d = b.powi(2) - 4.0 * a * c;
    let x1;
    let x2;
    if a != 0.0 && d >= 0.0 {
        x1 = (-b + d.sqrt()) / (2.0 * a);
        x2 = (-b - d.sqrt()) / (2.0 * a);
    } else {
        x1 = 0.0;
        x2 = 0.0;
    }

    // Salida
    println!();
    println!("x1: {}", x1);
    println!("x2: {}", x2);
}
