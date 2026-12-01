// Problema 056: Suma de los primeros N numeros naturales (Para)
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

    // Proceso: acumular la suma de 1 hasta numero usando for
    let mut suma = 0;
    for i in 1..=numero {
        suma += i;
    }

    // Salida de resultados
    println!();
    println!("Suma: {}", suma);
}
