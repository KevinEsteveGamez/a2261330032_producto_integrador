// Problema 011: Mayor de dos numeros enteros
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
    let n1 = leer_entero("Numero 1: ");
    let n2 = leer_entero("Numero 2: ");

    // Proceso
    let mut m = 0;
    if n1 > n2 {
        m = n1;
    }
    if n2 > n1 {
        m = n2;
    }

    // Salida
    println!();
    println!("Mayor: {}", m);
}
