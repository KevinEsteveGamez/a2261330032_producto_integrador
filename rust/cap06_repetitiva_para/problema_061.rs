// Problema 061: Cuadrado mediante suma de impares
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

    // Proceso: N^2 = suma de los primeros N impares (2*i - 1)
    let mut cuadrado = 0;
    for i in 1..=numero {
        cuadrado += 2 * i - 1;
    }

    // Salida de resultados
    println!();
    println!("Cuadrado: {}", cuadrado);
}
