// Problema 040: Conversion a numeros romanos (< 4000)
// Capitulo 4: Estructura selectiva multiple

use std::io::{self, Write};

fn leer_entero(mensaje: &str) -> i32 {
    print!("{}", mensaje);
    io::stdout().flush().unwrap();
    let mut entrada = String::new();
    io::stdin().read_line(&mut entrada).unwrap();
    entrada.trim().parse::<i32>().unwrap_or(0)
}

fn main() {
    // Entrada
    let mut numero = leer_entero("Numero: ");

    // Proceso
    let mut romano = String::new();
    if numero > 0 && numero <= 3999 {
        let unidades = numero % 10;
        numero /= 10;
        let decenas = numero % 10;
        numero /= 10;
        let centenas = numero % 10;
        numero /= 10;
        let millares = numero % 10;

        romano.push_str(match millares {
            1 => "M",
            2 => "MM",
            3 => "MMM",
            _ => "",
        });

        romano.push_str(match centenas {
            1 => "C",
            2 => "CC",
            3 => "CCC",
            4 => "CD",
            5 => "D",
            6 => "DC",
            7 => "DCC",
            8 => "DCCC",
            9 => "CM",
            _ => "",
        });

        romano.push_str(match decenas {
            1 => "X",
            2 => "XX",
            3 => "XXX",
            4 => "XL",
            5 => "L",
            6 => "LX",
            7 => "LXX",
            8 => "LXXX",
            9 => "XC",
            _ => "",
        });

        romano.push_str(match unidades {
            1 => "I",
            2 => "II",
            3 => "III",
            4 => "IV",
            5 => "V",
            6 => "VI",
            7 => "VII",
            8 => "VIII",
            9 => "IX",
            _ => "",
        });
    }

    // Salida
    println!();
    println!("Romano: {}", romano);
}
