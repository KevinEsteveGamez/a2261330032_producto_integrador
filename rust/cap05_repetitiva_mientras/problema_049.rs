// Problema 049: Inverso de un numero entero (Mientras)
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
    let mut inverso = 0;
    while numero > 0 {
        let digito = numero % 10;
        numero /= 10;
        inverso = inverso * 10 + digito;
    }

    // Salida
    println!();
    println!("Inverso: {}", inverso);
}
