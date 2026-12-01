// Problema 89: Determinar si una letra es vocal (usando mayuscula)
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
    let entrada = leer_linea("Letra: ");
    let l = entrada.chars().next().unwrap_or(' ').to_ascii_uppercase();

    // Proceso
    let r = if l == 'A' || l == 'E' || l == 'I' || l == 'O' || l == 'U' {
        "ES VOCAL"
    } else {
        "NO ES VOCAL"
    };

    // Salida
    println!();
    println!("Respuesta: {}", r);
}
