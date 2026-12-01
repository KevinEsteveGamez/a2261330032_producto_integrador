// Problema 051: Cociente y residuo por restas sucesivas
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
    let numerador = leer_entero("Numerador: ");
    let denominador = leer_entero("Denominador: ");

    // Proceso
    let mut cociente = 0;
    let mut residuo = numerador;
    while residuo >= denominador {
        residuo -= denominador;
        cociente += 1;
    }

    // Salida
    println!();
    println!("Cociente: {}", cociente);
    println!("Residuo: {}", residuo);
}
