// Problema 002: Cociente y residuo de dos numeros enteros
// Capitulo 2: Estructura secuencial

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
    let c = n1 / n2;
    let r = n1 % n2;

    // Salida
    println!();
    println!("Cociente: {}", c);
    println!("Residuo: {}", r);
}
