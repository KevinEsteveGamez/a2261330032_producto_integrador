// Problema 029: Determinar si una letra es vocal (selectiva multiple)
// Capitulo 4: Estructura selectiva multiple

use std::io::{self, Write};

fn leer_caracter(mensaje: &str) -> char {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().chars().next().unwrap_or('\0')
}

fn main() {
    // Entrada
    let letra = leer_caracter("Letra: ");

    // Proceso
    let resultado = if letra == 'a' || letra == 'A' {
        "ES VOCAL"
    } else if letra == 'e' || letra == 'E' {
        "ES VOCAL"
    } else if letra == 'i' || letra == 'I' {
        "ES VOCAL"
    } else if letra == 'o' || letra == 'O' {
        "ES VOCAL"
    } else if letra == 'u' || letra == 'U' {
        "ES VOCAL"
    } else {
        "NO ES VOCAL"
    };

    // Salida
    println!();
    println!("Resultado: {}", resultado);
}
