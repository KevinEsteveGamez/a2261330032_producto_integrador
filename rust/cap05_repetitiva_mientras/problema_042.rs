// Problema 042: Cantidad de enteros en un rango (Mientras)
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
    let num_inicial = leer_entero("Num. Inicial: ");
    let num_final = leer_entero("Num. Final: ");

    // Proceso
    let mut cantidad = 0;
    let mut indice = num_inicial + 1;
    while indice < num_final {
        cantidad += 1;
        indice += 1;
    }

    // Salida
    println!();
    println!("Cantidad: {}", cantidad);
}
