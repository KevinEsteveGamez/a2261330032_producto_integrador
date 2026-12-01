// Problema 068: Determinar si un numero es primo (Para)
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

    // Proceso: determinar si el numero es primo
    let mut es_primo = numero >= 2;
    if es_primo {
        for i in 2..=(numero / 2) {
            if numero % i == 0 {
                es_primo = false;
                break;
            }
        }
    }

    let respuesta = if es_primo { "ES PRIMO" } else { "NO ES PRIMO" };

    // Salida de resultados
    println!();
    println!("Respuesta: {}", respuesta);
}
