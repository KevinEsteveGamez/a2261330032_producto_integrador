// Problema 018: Ordenar tres numeros (mayor, intermedio y menor)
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
    let n1 = leer_entero("Numero 1: ");
    let n2 = leer_entero("Numero 2: ");
    let n3 = leer_entero("Numero 3: ");

    // Proceso
    let mayor;
    if n1 > n2 && n1 > n3 {
        mayor = n1;
    } else {
        if n2 > n1 && n2 > n3 {
            mayor = n2;
        } else {
            mayor = n3;
        }
    }

    let menor;
    if n1 < n2 && n1 < n3 {
        menor = n1;
    } else {
        if n2 < n1 && n2 < n3 {
            menor = n2;
        } else {
            menor = n3;
        }
    }

    let inter = (n1 + n2 + n3) - (mayor + menor);

    // Salida
    println!();
    println!("Mayor: {}", mayor);
    println!("Intermedio: {}", inter);
    println!("Menor: {}", menor);
}
