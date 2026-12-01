// Problema 054: Validar si un numero pertenece a una base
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
    let mut numero = leer_entero("Numero: ");
    let base = leer_entero("Base: ");

    // Proceso
    let mut bandera = true;
    while numero > 0 && bandera {
        let digito = numero % 10;
        numero /= 10;
        if digito >= base {
            bandera = false;
        }
    }

    let resultado = if bandera {
        "BASE CORRECTA"
    } else {
        "BASE INCORRECTA"
    };

    // Salida
    println!();
    println!("Resultado: {}", resultado);
}
