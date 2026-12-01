// Problema 026: Estacion del anio por numero (1 a 4)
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
    let numero = leer_entero("Numero: ");

    // Proceso
    let estacion = match numero {
        1 => "VERANO",
        2 => "OTONO",
        3 => "INVIERNO",
        4 => "PRIMAVERA",
        _ => "",
    };

    // Salida
    println!();
    println!("Estacion: {}", estacion);
}
