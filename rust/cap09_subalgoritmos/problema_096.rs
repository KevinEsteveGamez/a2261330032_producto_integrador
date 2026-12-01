// Problema 96: Suma de dos enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim().parse().expect("Se esperaba un numero entero")
}

// Funcion para sumar dos enteros
fn sumar(num1: i32, num2: i32) -> i32 {
    let s = num1 + num2;
    s
}

fn main() {
    // Entrada
    let n1 = leer_entero("Numero 1: ");
    let n2 = leer_entero("Numero 2: ");

    // Proceso
    let s = sumar(n1, n2);

    // Salida
    println!();
    println!("Suma: {}", s);
}
