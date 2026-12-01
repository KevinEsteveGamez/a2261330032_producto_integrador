// Problema 041: Suma de los primeros N numeros naturales (Mientras)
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
    let numero = leer_entero("Numero: ");

    // Proceso
    let mut suma = 0;
    let mut indice = 1;
    while indice <= numero {
        suma += indice;
        indice += 1;
    }

    // Salida
    println!();
    println!("Suma: {}", suma);
}
