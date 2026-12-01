// Problema 062: Determinar si un numero es perfecto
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

    // Proceso: sumar los divisores propios del numero
    let mut suma_divisores = 0;
    for i in 1..=(numero / 2) {
        if numero % i == 0 {
            suma_divisores += i;
        }
    }

    let resultado = if numero > 0 && numero == suma_divisores {
        "PERFECTO"
    } else {
        "NO ES PERFECTO"
    };

    // Salida de resultados
    println!();
    println!("Resultado: {}", resultado);
}
