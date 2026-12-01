// Problema 102: Ordenar vector de 4 enteros con procedimiento Ordenar
// Capitulo 9: SubAlgoritmos (procedimientos y funciones)

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().expect("Error al vaciar salida");
    let mut linea = String::new();
    io::stdin().read_line(&mut linea).expect("Error al leer entrada");
    linea.trim().parse().expect("Se esperaba un numero entero")
}

// Procedimiento de ordenamiento burbuja sobre arreglo de 4 enteros por referencia
fn ordenar(num: &mut [i32; 4]) {
    let li: usize = 0;
    let ls: usize = 3;
    for _i in li..ls {
        for j in li..ls {
            if num[j] > num[j + 1] {
                let tmp = num[j];
                num[j] = num[j + 1];
                num[j + 1] = tmp;
            }
        }
    }
}

fn main() {
    // Entrada
    let mut n = [0i32; 4];
    for i in 0..4 {
        let mensaje = format!("Numero {}: ", i + 1);
        n[i] = leer_entero(&mensaje);
    }

    // Proceso
    ordenar(&mut n);

    // Salida
    println!();
    println!("Ordenado");
    for i in 0..4 {
        println!("Numero {}: {}", i + 1, n[i]);
    }
}
