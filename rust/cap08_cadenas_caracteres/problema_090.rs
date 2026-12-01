// Problema 90: Clasificar caracter (letra, numero o simbolo)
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
    let c = entrada.chars().next().unwrap_or('\0').to_ascii_uppercase();

    // Proceso
    let a = c as u32;
    let r = if (48..=57).contains(&a) {
        "ES NUMERO"
    } else if (65..=90).contains(&a) {
        "ES LETRA"
    } else {
        "ES SIMBOLO"
    };

    // Salida
    println!();
    println!("Resultado: {}", r);
}
