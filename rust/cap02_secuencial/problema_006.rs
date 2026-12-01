// Problema 006: Inverso de un numero de 5 digitos
// Capitulo 2: Estructura secuencial

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i64 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i64>().unwrap()
}

fn main() {
    // Entrada
    let mut n = leer_entero("Numero: ");

    // Proceso (4 divisiones sucesivas entre 10)
    let mut r = n % 10;
    n = n / 10;
    let mut ni = r * 10;

    r = n % 10;
    n = n / 10;
    ni = (ni + r) * 10;

    r = n % 10;
    n = n / 10;
    ni = (ni + r) * 10;

    r = n % 10;
    n = n / 10;
    ni = (ni + r) * 10;

    ni = ni + n;

    // Salida
    println!();
    println!("Inverso: {}", ni);
}
