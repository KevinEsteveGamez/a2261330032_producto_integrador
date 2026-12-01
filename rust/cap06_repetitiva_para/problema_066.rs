// Problema 066: Multiplos de M en un rango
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
    let num_inicial = leer_entero("Num. Inicial: ");
    let num_final = leer_entero("Num. Final: ");
    let num_multiplo = leer_entero("Num. Multiplo: ");

    // Proceso: contar multiplos de num_multiplo en el rango
    let mut cantidad = 0;
    if num_multiplo != 0 {
        for i in num_inicial..=num_final {
            if i % num_multiplo == 0 {
                cantidad += 1;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Cantidad: {}", cantidad);
}
