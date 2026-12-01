// Problema 063: Numeros amigos (Para)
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
    let numero1 = leer_entero("Numero 1: ");
    let numero2 = leer_entero("Numero 2: ");

    // Proceso: calcular la suma de divisores propios de cada numero
    let mut suma1 = 0;
    let mut suma2 = 0;

    for i in 1..=(numero1 / 2) {
        if numero1 % i == 0 {
            suma1 += i;
        }
    }

    for i in 1..=(numero2 / 2) {
        if numero2 % i == 0 {
            suma2 += i;
        }
    }

    let resultado = if numero1 == suma2 && numero2 == suma1 {
        "SON AMIGOS"
    } else {
        "NO SON AMIGOS"
    };

    // Salida de resultados
    println!();
    println!("Resultado: {}", resultado);
}
