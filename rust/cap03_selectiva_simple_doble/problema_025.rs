// Problema 025: Hora del siguiente segundo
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
    let mut h = leer_entero("Hora: ");
    let mut m = leer_entero("Minuto: ");
    let mut s = leer_entero("Segundo: ");

    // Proceso
    s = s + 1;
    if s == 60 {
        s = 0;
        m = m + 1;
        if m == 60 {
            m = 0;
            h = h + 1;
            if h == 24 {
                h = 0;
            }
        }
    }

    // Salida
    println!();
    println!("Hora: {}", h);
    println!("Minuto: {}", m);
    println!("Segundo: {}", s);
}
