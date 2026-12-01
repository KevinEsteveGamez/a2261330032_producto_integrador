// Problema 020: Descuento e impuesto en restaurante (3 rangos)
// Capitulo 3: Estructura selectiva simple y doble

use std::io::{self, Write};

fn leer_real(mensaje: &str) -> f64 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<f64>().unwrap()
}

fn main() {
    // Constantes
    const D1: f64 = 0.1;
    const D2: f64 = 0.2;
    const D3: f64 = 0.3;
    const IGV: f64 = 0.19;

    // Entrada
    let c = leer_real("Consumo: ");

    // Proceso
    let m_d;
    if c > 200.0 {
        m_d = c * D3;
    } else {
        if c > 100.0 {
            m_d = c * D2;
        } else {
            m_d = c * D1;
        }
    }
    let m_igv = (c - m_d) * IGV;
    let p = c - m_d + m_igv;

    // Salida
    println!();
    println!("Monto descuento: {}", m_d);
    println!("Impuesto IGV: {}", m_igv);
    println!("Importe a pagar: {}", p);
}
