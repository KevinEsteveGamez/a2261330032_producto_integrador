// Problema 023: Ecuacion de primer grado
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

    // Proceso
    let x;
    if a != 0.0 {
        x = -b / a;
    } else {
        x = 0.0;
    }

    // Salida
    println!();
    println!("x: {}", x);
}
