// Problema 048: Numeros amigos (Mientras)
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
    let numero1 = leer_entero("Numero 1: ");
    let numero2 = leer_entero("Numero 2: ");

    // Proceso
    let mut suma1 = 0;
    let mut indice = 1;
    while indice <= numero1 / 2 {
        if numero1 % indice == 0 {
            suma1 += indice;
        }
        indice += 1;
    }

    let mut suma2 = 0;
    indice = 1;
    while indice <= numero2 / 2 {
        if numero2 % indice == 0 {
            suma2 += indice;
        }
        indice += 1;
    }

    let resultado = if numero1 == suma2 && numero2 == suma1 {
        "SON AMIGOS"
    } else {
        "NO SON AMIGOS"
    };

    // Salida
    println!();
    println!("Resultado: {}", resultado);
}
