// Problema 032: Estacion del anio segun dia y mes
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

    // Proceso
    let estacion = match mes {
        1 | 2 | 3 => {
            if mes == 3 && dia > 20 {
                "OTONO"
            } else {
                "VERANO"
            }
        }
        4 | 5 | 6 => {
            if mes == 6 && dia > 21 {
                "INVIERNO"
            } else {
                "OTONO"
            }
        }
        7 | 8 | 9 => {
            if mes == 9 && dia > 22 {
                "PRIMAVERA"
            } else {
                "INVIERNO"
            }
        }
        10 | 11 | 12 => {
            if mes == 12 && dia > 20 {
                "VERANO"
            } else {
                "PRIMAVERA"
            }
        }
        _ => "",
    };

    // Salida
    println!();
    println!("Estacion: {}", estacion);
}
