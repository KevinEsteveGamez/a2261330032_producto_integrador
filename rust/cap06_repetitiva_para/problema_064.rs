// Problema 064: Suma de serie de fracciones i/(i+1)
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

    // Proceso: acumular la serie 1/2 + 2/3 + ... + (numero-1)/numero
    let mut suma: f64 = 0.0;
    for i in 1..numero {
        suma += (i as f64) / ((i + 1) as f64);
    }

    // Salida de resultados
    println!();
    println!("Suma: {:.6}", suma);
}
