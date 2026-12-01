// Problema 93: Contar repeticiones de una letra en una frase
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
    let f = leer_linea("Frase: ");
    let l = leer_linea("Letra: ");

    // Proceso
    let letra_mayus = l.chars().next().map(|ch| ch.to_ascii_uppercase());
    let mut c: i32 = 0;
    for ch in f.chars() {
        if Some(ch.to_ascii_uppercase()) == letra_mayus {
            c += 1;
        }
    }

    // Salida
    println!();
    println!("Cantidad: {}", c);
}
