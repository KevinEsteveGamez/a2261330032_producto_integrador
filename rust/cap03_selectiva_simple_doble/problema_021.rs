// Problema 021: Tipo de clima segun temperatura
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
    let t = leer_entero("Temperatura: ");

    // Proceso
    let c;
    if t < 10 {
        c = "FRIO";
    } else {
        if t >= 10 && t <= 20 {
            c = "NUBLADO";
        } else {
            if t >= 21 && t <= 30 {
                c = "CALOR";
            } else {
                c = "TROPICAL";
            }
        }
    }

    // Salida
    println!();
    println!("Clima: {}", c);
}
