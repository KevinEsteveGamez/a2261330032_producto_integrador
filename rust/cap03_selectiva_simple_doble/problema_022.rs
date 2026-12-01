// Problema 022: Descuento o recargo segun cliente y forma de pago
// Capitulo 3: Estructura selectiva simple y doble

use std::io::{self, Write};

fn leer_real(mensaje: &str) -> f64 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<f64>().unwrap()
}

fn leer_caracter(mensaje: &str) -> char {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().chars().next().unwrap()
}

fn main() {
    // Constantes
    const DESC_G: f64 = 0.15;
    const DESC_A: f64 = 0.20;
    const REC_G: f64 = 0.10;
    const REC_A: f64 = 0.05;

    // Entrada
    let mc = leer_real("Monto de compra: ");
    let tc = leer_caracter("Tipo de cliente: ");
    let fp = leer_caracter("Forma de pago: ");

    // Proceso
    let m;
    let tp;
    let r;
    if tc == 'G' {
        if fp == 'C' {
            m = mc * DESC_G;
            tp = mc - m;
            r = "DESCUENTO 15%";
        } else {
            m = mc * REC_G;
            tp = mc + m;
            r = "RECARGO 10%";
        }
    } else {
        if fp == 'C' {
            m = mc * DESC_A;
            tp = mc - m;
            r = "DESCUENTO 20%";
        } else {
            m = mc * REC_A;
            tp = mc + m;
            r = "RECARGO 5%";
        }
    }

    // Salida
    println!();
    println!("{}: {}", r, m);
    println!("Total a pagar: {}", tp);
}
