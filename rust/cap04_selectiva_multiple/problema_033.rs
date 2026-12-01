// Problema 033: Facultad de ingreso segun puntaje
// Capitulo 4: Estructura selectiva multiple

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i32>().unwrap_or(0)
}

fn main() {
    // Entrada
    let puntaje = leer_entero("Puntaje: ");

    // Proceso
    let facultad = if (70..=79).contains(&puntaje) {
        "CIENCIAS"
    } else if (80..=89).contains(&puntaje) {
        "INDUSTRIAL"
    } else if (90..=99).contains(&puntaje) {
        "ELECTRONICA"
    } else if puntaje >= 100 {
        "SISTEMAS"
    } else {
        "NINGUNA"
    };

    // Salida
    println!();
    println!("Facultad: {}", facultad);
}
