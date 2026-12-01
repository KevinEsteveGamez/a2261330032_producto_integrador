// Problema 015: Numero par o impar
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
    let r;
    if n % 2 == 0 {
        r = "PAR";
    } else {
        r = "IMPAR";
    }

    // Salida
    println!();
    println!("Resultado: {}", r);
}
