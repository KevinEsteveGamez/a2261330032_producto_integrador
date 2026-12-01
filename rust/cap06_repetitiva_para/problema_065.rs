// Problema 065: Cantidad de positivos y negativos en un rango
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

    // Proceso: contar positivos y negativos en el rango excluyendo 0
    let mut cant_positivo = 0;
    let mut cant_negativo = 0;
    for i in num_inicial..=num_final {
        if i != 0 {
            if i < 0 {
                cant_negativo += 1;
            } else {
                cant_positivo += 1;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Cant. Positivo: {}", cant_positivo);
    println!("Cant. Negativo: {}", cant_negativo);
}
