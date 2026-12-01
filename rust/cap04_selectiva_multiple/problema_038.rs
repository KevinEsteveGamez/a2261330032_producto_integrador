// Problema 038: Validacion de una fecha (con anios bisiestos)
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
    let dia = leer_entero("Dia: ");
    let mes = leer_entero("Mes: ");
    let anio = leer_entero("Anio: ");

    // Proceso
    let dia_max = match mes {
        1 | 3 | 5 | 7 | 8 | 10 | 12 => 31,
        4 | 6 | 9 | 11 => 30,
        2 => {
            if anio % 4 == 0 && (anio % 100 != 0 || anio % 400 == 0) {
                29
            } else {
                28
            }
        }
        _ => 0,
    };

    let respuesta = if (dia > 0 && dia <= dia_max) && (mes > 0 && mes < 13) && anio > 0 {
        "CORRECTO"
    } else {
        "INCORRECTO"
    };

    // Salida
    println!();
    println!("Respuesta: {}", respuesta);
}
