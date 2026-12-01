// Problema 97: Mayor de dos enteros con funcion Mayor
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim().parse().expect("Se esperaba un numero entero")
}

// Funcion para determinar el mayor de dos enteros
fn mayor(n1: i32, n2: i32) -> i32 {
    let mut m = 0;
    if n1 > n2 {
        m = n1;
    }
    if n2 > n1 {
        m = n2;
    }
    m
}

fn main() {
    // Entrada
    let n1 = leer_entero("Numero 1: ");
    let n2 = leer_entero("Numero 2: ");

    // Proceso
    let m = mayor(n1, n2);

    // Salida
    println!();
    println!("Mayor: {}", m);
}
