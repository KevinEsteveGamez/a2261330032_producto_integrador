// Problema 055: Conversion de base 10 a otra base menor que 10
// Capitulo 5: Estructura repetitiva Mientras

use std::io::{self, Write};

fn leer_entero_largo(mensaje: &str) -> i64 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i64>().unwrap_or(0)
}

fn main() {
    // Entrada
    let mut numero = leer_entero_largo("Numero Base 10: ");
    let base = leer_entero_largo("Convertir a base: ");

    // Proceso
    let mut resultado: i64 = 0;
    let mut factor: i64 = 1;
    while numero > 0 {
        let digito = numero % base;
        numero /= base;
        resultado += digito * factor;
        factor *= 10;
    }

    // Salida
    println!();
    println!("Resultado: {}", resultado);
}
