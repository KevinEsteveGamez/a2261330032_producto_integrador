// Problema 86: Cantidad de caracteres de un nombre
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
    let nom = leer_linea("Nombre: ");

    // Proceso
    let can = nom.chars().count();

    // Salida
    println!();
    println!("Cantidad: {}", can);
}
