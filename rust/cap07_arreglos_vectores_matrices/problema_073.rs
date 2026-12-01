// Problema 073: Multiplos de un divisor en un vector de 5 numeros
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
    let divisor = leer_entero("Divisor: ");

    // Proceso: contar cuantos elementos son multiplos del divisor
    let mut cantidad = 0;
    if divisor != 0 {
        for i in 0..numeros.len() {
            if numeros[i] % divisor == 0 {
                cantidad += 1;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Cantidad: {}", cantidad);
}
