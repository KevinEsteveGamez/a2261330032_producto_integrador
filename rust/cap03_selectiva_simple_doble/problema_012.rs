// Problema 012: Numero positivo, negativo o neutro
// Capitulo 3: Estructura selectiva simple y doble

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i32>().unwrap()
}

fn main() {
    // Entrada
    let n = leer_entero("Numero: ");

    // Proceso
    let mut r = "";
    if n > 0 {
        r = "POSITIVO";
    }
    if n < 0 {
        r = "NEGATIVO";
    }
    if n == 0 {
        r = "NEUTRO";
    }

    // Salida
    println!();
    println!("Resultado: {}", r);
}
