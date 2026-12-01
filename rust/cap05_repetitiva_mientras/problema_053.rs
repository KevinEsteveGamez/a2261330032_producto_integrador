// Problema 053: Determinar si un numero es primo (Mientras)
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
    let mut bandera = numero >= 2;
    let mut indice = 2;
    while indice <= numero / 2 && bandera {
        if numero % indice == 0 {
            bandera = false;
        }
        indice += 1;
    }

    let respuesta = if bandera {
        "ES PRIMO"
    } else {
        "NO ES PRIMO"
    };

    // Salida
    println!();
    println!("Respuesta: {}", respuesta);
}
