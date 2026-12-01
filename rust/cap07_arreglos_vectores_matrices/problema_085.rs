// Problema 085: Ordenar todos los elementos de una matriz 3x3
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
    let mut matriz = [[0; 3]; 3];
    let mut vector_aux = [0; 9];

    // Entrada de datos
    for i in 0..3 {
        for j in 0..3 {
            let etiqueta = format!("Numero ({},{}): ", i, j);
            matriz[i][j] = leer_entero(&etiqueta);
        }
    }

    // Proceso: aplanar la matriz 3x3 en un vector de 9 elementos
    let mut indice = 0;
    for i in 0..3 {
        for j in 0..3 {
            vector_aux[indice] = matriz[i][j];
            indice += 1;
        }
    }

    // Ordenamiento burbuja sobre el vector auxiliar
    let limite_sup = vector_aux.len() - 1;
    for _ in 0..limite_sup {
        for j in 0..limite_sup {
            if vector_aux[j] > vector_aux[j + 1] {
                let temporal = vector_aux[j + 1];
                vector_aux[j + 1] = vector_aux[j];
                vector_aux[j] = temporal;
            }
        }
    }

    // Regresar el vector ordenado a la matriz 3x3
    indice = 0;
    for i in 0..3 {
        for j in 0..3 {
            matriz[i][j] = vector_aux[indice];
            indice += 1;
        }
    }

    // Salida de resultados
    println!();
    println!("Ordenado");
    for i in 0..3 {
        for j in 0..3 {
            println!("Numero ({},{}): {}", i, j, matriz[i][j]);
        }
    }
}
