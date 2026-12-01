// Problema 028: Calculadora aritmetica basica (+, -, *, /)
// Capitulo 4: Estructura selectiva multiple

use std::io::{self, Write};

fn leer_caracter(mensaje: &str) -> char {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().chars().next().unwrap_or('\0')
}

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i32>().unwrap_or(0)
}

fn main() {
    // Entrada
    let operacion = leer_caracter("Operacion: ");
    let numero1 = leer_entero("Numero 1: ");
    let numero2 = leer_entero("Numero 2: ");

    // Proceso
    let resultado = match operacion {
        '+' => numero1 + numero2,
        '-' => numero1 - numero2,
        '*' => numero1 * numero2,
        '/' => {
            if numero2 != 0 {
                numero1 / numero2
            } else {
                0
            }
        }
        _ => 0,
    };

    // Salida
    println!();
    println!("Resultado: {}", resultado);
}
