// Problema 94: Frase sin espacios en blanco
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
    let caracteres: Vec<char> = f1.chars().collect();
    let mut p: usize = 0;
    let mut f2 = String::new();
    for i in 0..caracteres.len() {
        if caracteres[i] == ' ' {
            let t: String = caracteres[p..i].iter().collect();
            p = i + 1;
            f2.push_str(&t);
        }
    }
    let t: String = caracteres[p..].iter().collect();
    f2.push_str(&t);

    // Salida
    println!();
    println!("Frase sin espacios: {}", f2);
}
