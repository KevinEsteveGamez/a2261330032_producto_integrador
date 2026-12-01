// Problema 88: Codigo ASCII de un caracter
// Capitulo 8: Cadenas de caracteres

use std::io::{self, Write};

fn leer_linea(mensaje: &str) -> String {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim_end_matches(&['\r', '\n'][..]).to_string()
}

fn main() {
    // Entrada
    let entrada = leer_linea("Caracter: ");
    let c = entrada.chars().next().unwrap_or('\0');

    // Proceso
    let a = c as u32;

    // Salida
    println!();
    println!("ASCII: {}", a);
}
