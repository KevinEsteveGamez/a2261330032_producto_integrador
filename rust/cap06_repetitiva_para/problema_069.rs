// Problema 069: Cantidad de numeros primos hasta N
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

    // Proceso: contar cuantos numeros primos hay de 2 hasta numero
    let mut cantidad = 0;
    for i in 2..=numero {
        let mut es_primo = true;
        for j in 2..=(i / 2) {
            if i % j == 0 {
                es_primo = false;
                break;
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
