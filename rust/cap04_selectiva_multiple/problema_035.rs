// Problema 035: Nombre del mes y cantidad de dias (con anio bisiesto)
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
    let mes = leer_entero("Mes: ");
    let anio = leer_entero("Anio: ");

    // Proceso
    let (nombre_mes, dias) = match mes {
        1 => ("ENERO", 31),
        2 => {
            let es_bisiesto = anio % 4 == 0 && (anio % 100 != 0 || anio % 400 == 0);
            ("FEBRERO", if es_bisiesto { 29 } else { 28 })
        }
        3 => ("MARZO", 31),
        4 => ("ABRIL", 30),
        5 => ("MAYO", 31),
        6 => ("JUNIO", 30),
        7 => ("JULIO", 31),
        8 => ("AGOSTO", 31),
        9 => ("SEPTIEMBRE", 30),
        10 => ("OCTUBRE", 31),
        11 => ("NOVIEMBRE", 30),
        12 => ("DICIEMBRE", 31),
        _ => ("", 0),
    };

    // Salida
    println!();
    println!("Mes: {}", nombre_mes);
    println!("Dias: {}", dias);
}
