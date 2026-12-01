// Problema 027: Digito en letras (0 al 9)
// Capitulo 4: Estructura selectiva multiple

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
    let letra = match numero {
        0 => "CERO",
        1 => "UNO",
        2 => "DOS",
        3 => "TRES",
        4 => "CUATRO",
        5 => "CINCO",
        6 => "SEIS",
        7 => "SIETE",
        8 => "OCHO",
        9 => "NUEVE",
        _ => "",
    };

    // Salida
    println!();
    println!("Letra: {}", letra);
}
