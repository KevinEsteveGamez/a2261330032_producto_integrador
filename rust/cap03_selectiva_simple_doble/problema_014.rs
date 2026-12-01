// Problema 014: Multiplo de 3 y 5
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
    if n % 3 == 0 && n % 5 == 0 {
        r = "SI ES MULTIPLO DE 3 Y 5";
    } else {
        r = "NO ES MULTIPLO DE 3 Y 5";
    }

    // Salida
    println!();
    println!("Resultado: {}", r);
}
