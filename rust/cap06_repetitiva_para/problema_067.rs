// Problema 067: Factorial de un numero (Para)
// Capitulo 6: Estructura repetitiva Para
use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i64 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut entrada = String::new();
    io::stdin()
        .read_line(&mut entrada)
        .expect("Error al leer entrada");
    entrada
        .trim()
        .parse::<i64>()
        .expect("Debe ingresar un numero entero valido")
}

fn main() {
    // Entrada de datos
    let numero = leer_entero("Numero: ");

    // Proceso: calcular el factorial 1 * 2 * ... * numero
    let mut factorial: i64 = 1;
    for i in 1..=numero {
        factorial *= i;
    }

    // Salida de resultados
    println!();
    println!("Factorial: {}", factorial);
}
