// Problema 91: Primeros N caracteres de un nombre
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
    let n = leer_linea("Nombre: ");
    let c: usize = leer_linea("Cantidad: ").trim().parse().unwrap_or(0);

    // Proceso
    let r: String = n.chars().take(c).collect();

    // Salida
    println!();
    println!("Respuesta: {}", r);
}
