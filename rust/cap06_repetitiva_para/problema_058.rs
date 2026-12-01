// Problema 058: Cantidad de pares en un rango (Para)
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

    // Proceso: contar numeros pares estrictamente entre num_inicial y num_final
    let mut cant_pares = 0;
    for i in (num_inicial + 1)..num_final {
        if i % 2 == 0 {
            cant_pares += 1;
        }
    }

    // Salida de resultados
    println!();
    println!("Cant. Pares: {}", cant_pares);
}
