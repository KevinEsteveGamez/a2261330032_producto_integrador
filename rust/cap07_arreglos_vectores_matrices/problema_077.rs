// Problema 077: Ordenamiento burbuja de 4 numeros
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
    let mut numeros = [0; 4];

    // Entrada de datos
    for i in 0..numeros.len() {
        let etiqueta = format!("Numero {}: ", i + 1);
        numeros[i] = leer_entero(&etiqueta);
    }

    // Proceso: ordenamiento por intercambio (metodo burbuja)
    let limite_inf = 0;
    let limite_sup = numeros.len() - 1;
    for _ in limite_inf..limite_sup {
        for j in limite_inf..limite_sup {
            if numeros[j] > numeros[j + 1] {
                let temporal = numeros[j];
                numeros[j] = numeros[j + 1];
                numeros[j + 1] = temporal;
            }
        }
    }

    // Salida de resultados
    println!();
    println!("Ordenado");
    for i in 0..numeros.len() {
        println!("Numero {}: {}", i + 1, numeros[i]);
    }
}
