// Problema 101: Suma de vector de 5 enteros con funcion Sumar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim().parse().expect("Se esperaba un numero entero")
}

// Funcion para sumar los elementos de un vector de 5 enteros
fn sumar(num: &[i32; 5]) -> i32 {
    let mut s = 0;
    for i in 0..5 {
        s += num[i];
    }
    s
}

fn main() {
    // Entrada
    let mut n = [0i32; 5];
    for i in 0..5 {
        let mensaje = format!("Numero {}: ", i + 1);
        n[i] = leer_entero(&mensaje);
    }

    // Proceso
    let s = sumar(&n);

    // Salida
    println!();
    println!("Suma: {}", s);
}
