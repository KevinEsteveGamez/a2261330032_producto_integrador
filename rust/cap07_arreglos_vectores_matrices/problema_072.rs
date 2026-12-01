// Problema 072: Numero mayor en un vector de 5 elementos
// Capitulo 7: Arreglos (vectores y matrices)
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
    let mut numeros = [0; 5];

    // Entrada de datos
    for i in 0..numeros.len() {
        let etiqueta = format!("Numero {}: ", i + 1);
        numeros[i] = leer_entero(&etiqueta);
    }

    // Proceso: inicializar mayor con el primer elemento del vector
    let mut mayor = numeros[0];
    for i in 0..numeros.len() {
        if numeros[i] > mayor {
            mayor = numeros[i];
        }
    }

    // Salida de resultados
    println!();
    println!("Mayor: {}", mayor);
}
