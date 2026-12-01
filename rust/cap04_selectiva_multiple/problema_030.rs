// Problema 030: Estacion del anio segun numero de mes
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
    let mes = leer_entero("Mes: ");

    // Proceso
    let estacion = match mes {
        1 | 2 | 3 => "VERANO",
        4 | 5 | 6 => "OTONO",
        7 | 8 | 9 => "INVIERNO",
        10 | 11 | 12 => "PRIMAVERA",
        _ => "",
    };

    // Salida
    println!();
    println!("Estacion: {}", estacion);
}
