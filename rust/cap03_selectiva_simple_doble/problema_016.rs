// Problema 016: Mayor de tres numeros enteros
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
    let n3 = leer_entero("Numero 3: ");

    // Proceso
    let m;
    if n1 > n2 {
        if n1 > n3 {
            m = n1;
        } else {
            m = n3;
        }
    } else {
        if n2 > n3 {
            m = n2;
        } else {
            m = n3;
        }
    }

    // Salida
    println!();
    println!("Mayor: {}", m);
}
