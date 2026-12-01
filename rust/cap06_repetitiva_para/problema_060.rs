// Problema 060: Suma de pares e impares hasta N
// Capitulo 6: Estructura repetitiva Para
use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut entrada = String::new();
    io::stdin()
        .read_line(&mut entrada)
        .expect("Error al leer entrada");
    entrada
        .trim()
        .parse::<i32>()
        .expect("Debe ingresar un numero entero valido")
}

fn main() {
    // Entrada de datos
    let numero = leer_entero("Numero: ");

    // Proceso: sumar impares y pares hasta numero
    let mut suma_pares = 0;
    let mut suma_impares = 0;
    for i in (1..=numero).step_by(2) {
        suma_impares += i;
    }
    for i in (2..=numero).step_by(2) {
        suma_pares += i;
    }

    // Salida de resultados
    println!();
    println!("Suma pares: {}", suma_pares);
    println!("Suma impares: {}", suma_impares);
}
