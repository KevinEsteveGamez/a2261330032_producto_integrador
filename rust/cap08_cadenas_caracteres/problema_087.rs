// Problema 87: Nombre y apellido en mayuscula separados por coma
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
    let ape = leer_linea("Apellido: ");

    // Proceso
    let nom_ape = format!("{}, {}", nom, ape).to_uppercase();

    // Salida
    println!();
    println!("Nombre y Apellido: {}", nom_ape);
}
