// Problema 036: Precio por calidad y producto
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
    let calidad = leer_entero("Calidad: ");
    let producto = leer_entero("Producto: ");

    // Proceso
    let precio = match calidad {
        1 => match producto {
            1 => 5000,
            2 => 4500,
            3 => 4000,
            _ => 0,
        },
        2 => match producto {
            1 => 4500,
            2 => 4000,
            3 => 3500,
            _ => 0,
        },
        3 => match producto {
            1 => 4000,
            2 => 3500,
            3 => 3000,
            _ => 0,
        },
        _ => 0,
    };

    // Salida
    println!();
    println!("Precio: {}", precio);
}
