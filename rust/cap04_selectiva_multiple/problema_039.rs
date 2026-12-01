// Problema 039: Fecha del dia siguiente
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
    let mut dia = leer_entero("Dia: ");
    let mut mes = leer_entero("Mes: ");
    let mut anio = leer_entero("Anio: ");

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

    dia += 1;
    if dia > dia_max {
        dia = 1;
        mes += 1;
        if mes == 13 {
            mes = 1;
            anio += 1;
        }
    }

    // Salida
    println!();
    println!("Dia: {}", dia);
    println!("Mes: {}", mes);
    println!("Anio: {}", anio);
}
