// Problema 034: Importe de examen de admision
// Capitulo 4: Estructura selectiva multiple

use std::io::{self, Write};

fn leer_caracter(mensaje: &str) -> char {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada
        .trim()
        .chars()
        .next()
        .unwrap_or('\0')
        .to_ascii_uppercase()
}

fn main() {
    // Entrada
    let colegio = leer_caracter("Colegio: ");
    let nivel = leer_caracter("Nivel: ");

    // Proceso
    let monto_pagar = match colegio {
        'N' => match nivel {
            'A' => 300,
            'B' => 200,
            'C' => 100,
            _ => 0,
        },
        'P' => match nivel {
            'A' => 400,
            'B' => 300,
            'C' => 200,
            _ => 0,
        },
        _ => 0,
    };

    // Salida
    println!();
    println!("Monto a pagar: {}", monto_pagar);
}
