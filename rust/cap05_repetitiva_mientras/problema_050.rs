// Problema 050: Numero cubo perfecto (Armstrong)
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
    let mut temporal = numero;
    while temporal > 0 {
        let digito = temporal % 10;
        temporal /= 10;
        suma += digito * digito * digito;
    }

    let resultado = if numero == suma {
        "CUBO PERFECTO"
    } else {
        "NO ES CUBO PERFECTO"
    };

    // Salida
    println!();
    println!("Resultado: {}", resultado);
}
