// Problema 052: Numero capicua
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
    let mut inverso = 0;
    let mut temporal = numero;
    while temporal > 0 {
        let digito = temporal % 10;
        temporal /= 10;
        inverso = inverso * 10 + digito;
    }

    let resultado = if numero == inverso {
        "ES CAPICUA"
    } else {
        "NO ES CAPICUA"
    };

    // Salida
    println!();
    println!("Resultado: {}", resultado);
}
