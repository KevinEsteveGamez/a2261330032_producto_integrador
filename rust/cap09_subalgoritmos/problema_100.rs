// Problema 100: Factorial con funcion Factorial
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i64 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim().parse().expect("Se esperaba un numero entero")
}

// Funcion para calcular el factorial de un numero entero
fn factorial(num: i64) -> i64 {
    let mut f: i64 = 1;
    for i in 1..=num {
        f *= i;
    }
    f
}

fn main() {
    // Entrada
    let n = leer_entero("Numero: ");

    // Proceso
    let f = factorial(n);

    // Salida
    println!();
    println!("Factorial: {}", f);
}
