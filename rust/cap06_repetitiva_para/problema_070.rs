// Problema 070: Multiplo antecesor de un numero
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
    let divisor = leer_entero("Divisor: ");

    // Proceso: recorrer en orden descendente desde numero-1 hasta 1
    let mut respuesta = 0;
    if divisor != 0 {
        for i in (1..numero).rev() {
            if i % divisor == 0 {
                respuesta = i;
                break;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Respuesta: {}", respuesta);
}
