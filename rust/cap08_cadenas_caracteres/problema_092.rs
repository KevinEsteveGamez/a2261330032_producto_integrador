// Problema 92: Generar codigo a partir de un nombre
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

    // Proceso
    let caracteres: Vec<char> = n.chars().collect();
    let p = caracteres.first().map(|ch| ch.to_string()).unwrap_or_default();
    let t = caracteres.get(2).map(|ch| ch.to_string()).unwrap_or_default();
    let u = caracteres.last().map(|ch| ch.to_string()).unwrap_or_default();
    let l = caracteres.len().to_string();
    let c = format!("{}{}{}{}", p, t, u, l);

    // Salida
    println!();
    println!("Codigo: {}", c);
}
