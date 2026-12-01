// Problema 98: Par o impar con procedimiento ParImpar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim().parse().expect("Se esperaba un numero entero")
}

// Procedimiento que modifica el resultado mediante referencia mutable
fn par_impar(num: i32, res: &mut String) {
    res.clear();
    if num % 2 == 0 {
        res.push_str("PAR");
    } else {
        res.push_str("IMPAR");
    }
}

fn main() {
    // Entrada
    let n = leer_entero("Numero: ");

    // Proceso
    let mut r = String::new();
    par_impar(n, &mut r);

    // Salida
    println!();
    println!("Resultado: {}", r);
}
