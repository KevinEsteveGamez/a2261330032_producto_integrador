// Problema 95: Reemplazar espacios en blanco por asteriscos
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
    let f1 = leer_linea("Frase: ");

    // Proceso
    let mut f2 = String::new();
    for c in f1.chars() {
        if c == ' ' {
            f2.push('*');
        } else {
            f2.push(c);
        }
    }

    // Salida
    println!();
    println!("Frase encriptada: {}", f2);
}
