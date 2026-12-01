// Problema 003: IGV y precio de venta
// Capitulo 2: Estructura secuencial

use std::io::{self, Write};

fn leer_real(mensaje: &str) -> f64 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<f64>().unwrap()
}

fn main() {
    // Entrada
    let vv = leer_real("Valor de venta: ");

    // Proceso
    let igv = vv * 0.19;
    let pv = vv + igv;

    // Salida
    println!();
    println!("IGV: {}", igv);
    println!("Precio de venta: {}", pv);
}
