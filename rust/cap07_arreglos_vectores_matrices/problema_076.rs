// Problema 076: Elementos comunes entre dos vectores A y B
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
    let mut arreglo_a = [0; 4];
    let mut arreglo_b = [0; 4];

    // Entrada de datos del arreglo A
    println!("Arreglo A");
    println!("==========");
    for i in 0..arreglo_a.len() {
        let etiqueta = format!("Numero {}: ", i + 1);
        arreglo_a[i] = leer_entero(&etiqueta);
    }

    // Entrada de datos del arreglo B
    println!();
    println!("Arreglo B");
    println!("==========");
    for i in 0..arreglo_b.len() {
        let etiqueta = format!("Numero {}: ", i + 1);
        arreglo_b[i] = leer_entero(&etiqueta);
    }

    // Proceso: contar cuantos elementos de A se encuentran en B
    let mut cantidad = 0;
    for i in 0..arreglo_a.len() {
        for j in 0..arreglo_b.len() {
            if arreglo_a[i] == arreglo_b[j] {
                cantidad += 1;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Cantidad: {}", cantidad);
}
