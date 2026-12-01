// Problema 074: Cantidad de numeros primos en un vector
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

    // Proceso: contar cuantos elementos del vector son primos
    let mut cantidad = 0;
    for i in 0..numeros.len() {
        let mut es_primo = numeros[i] >= 2;
        if es_primo {
            for j in 2..=(numeros[i] / 2) {
                if numeros[i] % j == 0 {
                    es_primo = false;
                    break;
                }
            }
        }
        if es_primo {
            cantidad += 1;
        }
    }

    // Salida de resultados
    println!();
    println!("Cantidad: {}", cantidad);
}
