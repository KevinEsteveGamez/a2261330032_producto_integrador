// Problema 059: Cantidad de multiplos de 5 hasta N (Para)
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

    // Proceso: recorrer multiplos de 5 hasta numero con paso 5
    let mut cantidad = 0;
    for _ in (5..=numero).step_by(5) {
        cantidad += 1;
    }

    // Salida de resultados
    println!();
    println!("Cantidad: {}", cantidad);
}
