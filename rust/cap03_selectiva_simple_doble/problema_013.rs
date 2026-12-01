// Problema 013: Determinar si un caracter es vocal
// Capitulo 3: Estructura selectiva simple y doble

use std::io::{self, Write};

fn leer_caracter(mensaje: &str) -> char {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().chars().next().unwrap()
}

fn main() {
    // Entrada
    let c = leer_caracter("Caracter: ");

    // Proceso
    let mut r = "NO ES VOCAL";
    if c == 'a' || c == 'A' {
        r = "ES VOCAL";
    }
    if c == 'e' || c == 'E' {
        r = "ES VOCAL";
    }
    if c == 'i' || c == 'I' {
        r = "ES VOCAL";
    }
    if c == 'o' || c == 'O' {
        r = "ES VOCAL";
    }
    if c == 'u' || c == 'U' {
        r = "ES VOCAL";
    }

    // Salida
    println!();
    println!("Resultado: {}", r);
}
