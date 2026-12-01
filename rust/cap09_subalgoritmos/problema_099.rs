// Problema 99: Cantidad de digitos con funcion CantidadDigitos
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim().parse().expect("Se esperaba un numero entero")
}

// Funcion para contar los digitos de un numero entero positivo
fn cantidad_digitos(mut num: i32) -> i32 {
    let mut c = 0;
    while num > 0 {
        num /= 10;
        c += 1;
    }
    c
}

fn main() {
    // Entrada
    let n = leer_entero("Numero: ");

    // Proceso
    let c = cantidad_digitos(n);

    // Salida
    println!();
    println!("Cant. Digitos: {}", c);
}
