# Producto Integrador — 102 Algoritmos en 5 Lenguajes

Repositorio oficial del **Producto Integrador** de la asignatura **Fundamentos de Programación**, basado en la obra *Fundamentos de programación C++: Más de 100 algoritmos codificados* (2.ª edición, Editorial Macro) del **Ing. Ricardo Marcelo Villalobos**.

## Datos de Identificación

| Campo | Detalle |
| --- | --- |
| **Alumno** | Kevin Esteve Gamez Muñoz |
| **Matrícula** | `2261330032` |
| **Grupo** | 2° K |
| **Profesor** | Eduardo Álvarez Navarro |
| **Repositorio** | `a2261330032_producto_integrador` |
| **Total de algoritmos** | **102 problemas resueltos** (Capítulos 2 al 9) |
| **Lenguajes implementados** | **PSeInt**, **Java**, **C#**, **Python** y **Rust** (**510 programas verificados**) |

---

## Estructura del Repositorio

```text
a2261330032_producto_integrador/
├── pseint/      # 102 algoritmos ejecutables en PSeInt (.psc)
├── java/        # 102 programas en Java 27 (.java)
├── csharp/      # 102 programas en C# (.cs)
├── python/      # 102 programas en Python 3 (.py)
├── rust/        # 102 programas en Rust 2021 (.rs) + Cargo.toml
├── corridas/    # Resultados reales de compilación y ejecución verificada (JSON)
├── scripts/     # Catálogo de problemas, verificador automatizado, generador y combinador de PDF
└── pdf/         # Documentos PDF listos para entrega y guía de transcripción a mano
```

---

## Contenido por Capítulos

| Capítulo | Carpeta | Problemas | Cantidad | Programas (×5 lenguajes) |
| --- | --- | :---: | :---: | :---: |
| **Capítulo 2** — Estructura secuencial | `cap02_secuencial` | 001 – 010 | 10 | 50 |
| **Capítulo 3** — Estructura selectiva simple y doble | `cap03_selectiva_simple_doble` | 011 – 025 | 15 | 75 |
| **Capítulo 4** — Estructura selectiva múltiple | `cap04_selectiva_multiple` | 026 – 040 | 15 | 75 |
| **Capítulo 5** — Estructura repetitiva «Mientras» | `cap05_repetitiva_mientras` | 041 – 055 | 15 | 75 |
| **Capítulo 6** — Estructura repetitiva «Para» | `cap06_repetitiva_para` | 056 – 070 | 15 | 75 |
| **Capítulo 7** — Estructuras de datos: Arreglos (vectores y matrices) | `cap07_arreglos_vectores_matrices` | 071 – 085 | 15 | 75 |
| **Capítulo 8** — Cadenas de caracteres | `cap08_cadenas_caracteres` | 086 – 095 | 10 | 50 |
| **Capítulo 9** — SubAlgoritmos (procedimientos y funciones) | `cap09_subalgoritmos` | 096 – 102 | 7 | 35 |
| **Total** | **8 capítulos** | **001 – 102** | **102** | **510** |

---

## Instrucciones de Compilación y Ejecución

### 1. PSeInt
Abrir cualquier archivo `.psc` en **PSeInt** o ejecutarlo por consola:
```powershell
& "C:\Program Files (x86)\PSeInt\pseint.exe" pseint\cap02_secuencial\problema_001.psc --nouser --noinput --input=568 --input=454
```

### 2. Java
```powershell
javac -encoding UTF-8 java\cap02_secuencial\Problema001.java
java -cp java\cap02_secuencial Problema001
```

### 3. C#
```powershell
csc /utf8output csharp\cap02_secuencial\Problema001.cs
.\Problema001.exe
```

### 4. Python
```powershell
python python\cap02_secuencial\problema_001.py
```

### 5. Rust
Compilación individual con `rustc` o mediante Cargo desde la carpeta `rust/`:
```powershell
rustc --edition 2021 rust\cap02_secuencial\problema_001.rs -o problema_001.exe
.\problema_001.exe
```
O con Cargo:
```powershell
cd rust
cargo run --bin problema_001
```

---

## Verificación Automatizada de los 510 Programas

El repositorio incluye un verificador maestro que compila y ejecuta cada uno de los 510 programas con las entradas de prueba del libro y valida automáticamente las salidas:

```powershell
python scripts\ejecutar_y_verificar.py --desde 1 --hasta 102 --guardar
```

## Entregables PDF

En la carpeta `pdf/` se encuentran:
1. **`a2261330032_Producto_Integrador_Codigo_y_Corridas.pdf`**: Documento anexo completo con portada, índice y los 102 algoritmos implementados en PSeInt, Java, C#, Python y Rust junto con su corrida real verificada.
2. **`a2261330032_Producto_Integrador_Guia_Transcripcion_Mano.pdf`**: Guía limpia y ordenada con el enunciado y pseudocódigo corregido de los 102 algoritmos lista para transcribir a mano.

Para combinar el escaneo de tus algoritmos escritos a mano con el anexo de código y corridas:
```powershell
python scripts\unir_pdfs.py pdf\algoritmos_a_mano.pdf pdf\a2261330032_Producto_Integrador_Codigo_y_Corridas.pdf pdf\a2261330032_Producto_Integrador_FINAL.pdf
```
