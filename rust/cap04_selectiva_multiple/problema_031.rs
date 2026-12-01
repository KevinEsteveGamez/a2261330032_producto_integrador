// Problema 031: Categoria de un alumno segun promedio
// Capitulo 4: Estructura selectiva multiple

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i32>().unwrap_or(0)
}

fn main() {
    // Entrada
    let promedio = leer_entero("Promedio: ");

    // Proceso
    let categoria = match promedio {
        0..=5 => "PESIMO",
        6..=10 => "MALO",
        11..=14 => "REGULAR",
        15..=17 => "BUENO",
        18..=20 => "EXCELENTE",
        _ => "",
    };

    // Salida
    println!();
    println!("Categoria: {}", categoria);
}
