// Problema 037: Puntaje en el lanzamiento de tres dados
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
    let dado1 = leer_entero("Dado 1: ");
    let dado2 = leer_entero("Dado 2: ");
    let dado3 = leer_entero("Dado 3: ");

    // Proceso
    let premio = if dado1 == 6 && dado2 == 6 && dado3 == 6 {
        "ORO"
    } else if (dado1 == 6 && dado2 == 6)
        || (dado1 == 6 && dado3 == 6)
        || (dado2 == 6 && dado3 == 6)
    {
        "PLATA"
    } else if dado1 == 6 || dado2 == 6 || dado3 == 6 {
        "BRONCE"
    } else {
        "PERDIO"
    };

    // Salida
    println!();
    println!("Premio: {}", premio);
}
