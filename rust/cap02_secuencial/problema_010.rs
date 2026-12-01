// Problema 010: Conversion de segundos a horas, minutos y segundos
// Capitulo 2: Estructura secuencial

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i32>().unwrap()
}

fn main() {
    // Constantes
    const HORA: i32 = 3600;
    const MINUTO: i32 = 60;

    // Entrada
    let mut t = leer_entero("Tiempo en segundos: ");

    // Proceso
    let h = t / HORA;
    t = t % HORA;
    let m = t / MINUTO;
    let s = t % MINUTO;

    // Salida
    println!();
    println!("Hora: {}", h);
    println!("Minuto: {}", m);
    println!("Segundo: {}", s);
}
