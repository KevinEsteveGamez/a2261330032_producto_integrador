// Problema 075: Busqueda secuencial en un vector de 7 numeros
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
    let mut numeros = [0; 7];

    // Entrada de datos
    for i in 0..numeros.len() {
        let etiqueta = format!("Numero {}: ", i + 1);
        numeros[i] = leer_entero(&etiqueta);
    }
    let num_buscar = leer_entero("Numero a buscar: ");

    // Proceso: busqueda secuencial en el vector (posicion base 0)
    let mut respuesta = "NO EXISTE";
    let mut posicion: i32 = -1;
    for i in 0..numeros.len() {
        if numeros[i] == num_buscar {
            respuesta = "EXISTE";
            posicion = i as i32;
            break;
        }
    }

    // Salida de resultados
    println!();
    println!("Respuesta: {}", respuesta);
    println!("Posicion: {}", posicion);
}
