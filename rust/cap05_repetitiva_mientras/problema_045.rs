// Problema 045: Cantidad de digitos de un numero
// Capitulo 5: Estructura repetitiva Mientras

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
    let mut numero = leer_entero("Numero: ");

    // Proceso
    let mut cantidad = 0;
    while numero > 0 {
        numero /= 10;
        cantidad += 1;
    }

    // Salida
    println!();
    println!("Cant. Digitos: {}", cantidad);
}
