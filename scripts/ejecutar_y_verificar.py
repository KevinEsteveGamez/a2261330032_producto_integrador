#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script maestro de compilacion, ejecucion y verificacion de los 102 algoritmos
en 5 lenguajes: PSeInt, Java, C#, Python y Rust (510 programas en total).
"""

import argparse
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CATALOGO = RAIZ / "scripts" / "catalogo_problemas.json"
SALIDA_JSON = RAIZ / "corridas" / "resultados_verificados.json"

PSEINT_EXE = r"C:\Program Files (x86)\PSeInt\pseint.exe"
CSC_EXE = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
PYTHON_EXE = r"C:\Users\kevin\AppData\Local\Programs\Python\Python314\python.exe"
RUSTC_EXE = str(Path.home() / ".cargo" / "bin" / "rustc.exe")
JAVAC_EXE = "javac"
JAVA_EXE = "java"

LENGUAJES = ["pseint", "java", "csharp", "python", "rust"]


def ruta_archivo(problema, lenguaje):
    pid = problema["id"]
    carpeta = problema["carpeta"]
    if lenguaje == "pseint":
        return RAIZ / "pseint" / carpeta / f"problema_{pid:03d}.psc"
    if lenguaje == "java":
        return RAIZ / "java" / carpeta / f"Problema{pid:03d}.java"
    if lenguaje == "csharp":
        return RAIZ / "csharp" / carpeta / f"Problema{pid:03d}.cs"
    if lenguaje == "python":
        return RAIZ / "python" / carpeta / f"problema_{pid:03d}.py"
    if lenguaje == "rust":
        return RAIZ / "rust" / carpeta / f"problema_{pid:03d}.rs"
    raise ValueError(f"Lenguaje no soportado: {lenguaje}")


def decodificar(data):
    if isinstance(data, str):
        return data
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def formatear_corrida_interactiva(salida_cruda, entradas):
    """Inserta los valores de entrada leidos tras los primeros N prompts ': '."""
    texto = salida_cruda.replace("\r\n", "\n")
    resultado = []
    pos = 0
    for valor in entradas:
        idx = texto.find(": ", pos)
        if idx == -1:
            break
        resultado.append(texto[pos : idx + 2])
        resultado.append(f"{valor}\n")
        pos = idx + 2
    resto = texto[pos:]
    # Limpiar posible salto duplicado justo al final de prompts
    resultado.append(resto)
    return "".join(resultado).strip()


def extraer_zona_resultados(corrida_formateada, num_entradas):
    """Devuelve las lineas de salida posteriores a la lectura de entradas."""
    lineas = corrida_formateada.splitlines()
    # Saltar encabezados y las primeras num_entradas lineas de prompt
    vistas = 0
    inicio_res = 0
    for i, linea in enumerate(lineas):
        if ": " in linea:
            vistas += 1
            if vistas == num_entradas:
                inicio_res = i + 1
                break
    zona = "\n".join(lineas[inicio_res:]).strip()
    return zona if zona else corrida_formateada


def ejecutar_uno(problema, lenguaje, dir_temp_base):
    pid = problema["id"]
    archivo = ruta_archivo(problema, lenguaje)
    entradas = problema["entradas"]
    esperado = problema["esperado"]
    stdin_texto = "\n".join(entradas) + "\n"

    registro = {
        "id": pid,
        "lenguaje": lenguaje,
        "archivo": str(archivo.relative_to(RAIZ)).replace("\\", "/"),
        "exito": False,
        "error": "",
        "corrida": "",
        "comando": "",
    }

    if not archivo.exists():
        registro["error"] = f"Archivo no encontrado: {archivo}"
        return registro

    workdir = Path(dir_temp_base) / f"p{pid:03d}_{lenguaje}"
    workdir.mkdir(parents=True, exist_ok=True)

    try:
        if lenguaje == "pseint":
            cmd = [PSEINT_EXE, str(archivo), "--nouser", "--noinput"]
            for ent in entradas:
                cmd.append(f"--input={ent}")
            registro["comando"] = f"pseint {archivo.name} --nouser --noinput ..."
            proc = subprocess.run(cmd, capture_output=True, timeout=15)
            out = decodificar(proc.stdout).replace("\r\n", "\n").strip()
            err = decodificar(proc.stderr).replace("\r\n", "\n").strip()
            if proc.returncode != 0 or re.search(r"\bERROR\s+\d+:", out) or re.search(r"\bERROR\s+\d+:", err):
                registro["error"] = f"Error PSeInt (rc={proc.returncode}): {out} {err}".strip()
                return registro
            corrida = out

        elif lenguaje == "java":
            clase = f"Problema{pid:03d}"
            comp = subprocess.run(
                [JAVAC_EXE, "-encoding", "UTF-8", "-d", str(workdir), str(archivo)],
                capture_output=True,
                timeout=30,
            )
            if comp.returncode != 0:
                registro["error"] = f"Error compilacion Java: {decodificar(comp.stderr).strip()}"
                return registro
            registro["comando"] = f"javac {archivo.name} && java {clase}"
            proc = subprocess.run(
                [
                    JAVA_EXE,
                    "-Dfile.encoding=UTF-8",
                    "-Dstdout.encoding=UTF-8",
                    "-cp",
                    str(workdir),
                    clase,
                ],
                input=stdin_texto.encode("utf-8"),
                capture_output=True,
                timeout=15,
            )
            out = decodificar(proc.stdout)
            err = decodificar(proc.stderr).strip()
            if proc.returncode != 0:
                registro["error"] = f"Error ejecucion Java (rc={proc.returncode}): {err}"
                return registro
            corrida = formatear_corrida_interactiva(out, entradas)

        elif lenguaje == "csharp":
            exe = workdir / f"Problema{pid:03d}.exe"
            comp = subprocess.run(
                [CSC_EXE, "/nologo", "/utf8output", f"/out:{exe}", str(archivo)],
                capture_output=True,
                timeout=30,
            )
            if comp.returncode != 0:
                registro["error"] = (
                    f"Error compilacion C#: {decodificar(comp.stdout).strip()} {decodificar(comp.stderr).strip()}"
                )
                return registro
            registro["comando"] = f"csc {archivo.name} && Problema{pid:03d}.exe"
            proc = subprocess.run(
                [str(exe)],
                input=stdin_texto.encode("utf-8"),
                capture_output=True,
                timeout=15,
            )
            out = decodificar(proc.stdout)
            err = decodificar(proc.stderr).strip()
            if proc.returncode != 0:
                registro["error"] = f"Error ejecucion C# (rc={proc.returncode}): {err}"
                return registro
            corrida = formatear_corrida_interactiva(out, entradas)

        elif lenguaje == "python":
            registro["comando"] = f"python {archivo.name}"
            proc = subprocess.run(
                [PYTHON_EXE, "-X", "utf8", str(archivo)],
                input=stdin_texto.encode("utf-8"),
                capture_output=True,
                timeout=15,
            )
            out = decodificar(proc.stdout)
            err = decodificar(proc.stderr).strip()
            if proc.returncode != 0:
                registro["error"] = f"Error ejecucion Python (rc={proc.returncode}): {err}"
                return registro
            corrida = formatear_corrida_interactiva(out, entradas)

        elif lenguaje == "rust":
            exe = workdir / f"problema_{pid:03d}.exe"
            env = os.environ.copy()
            cargo_bin = str(Path.home() / ".cargo" / "bin")
            env["PATH"] = cargo_bin + os.pathsep + env.get("PATH", "")
            comp = subprocess.run(
                [RUSTC_EXE, "--edition", "2021", str(archivo), "-o", str(exe)],
                capture_output=True,
                timeout=45,
                env=env,
            )
            if comp.returncode != 0:
                registro["error"] = f"Error compilacion Rust: {decodificar(comp.stderr).strip()}"
                return registro
            registro["comando"] = f"rustc {archivo.name} && problema_{pid:03d}.exe"
            proc = subprocess.run(
                [str(exe)],
                input=stdin_texto.encode("utf-8"),
                capture_output=True,
                timeout=15,
                env=env,
            )
            out = decodificar(proc.stdout)
            err = decodificar(proc.stderr).strip()
            if proc.returncode != 0:
                registro["error"] = f"Error ejecucion Rust (rc={proc.returncode}): {err}"
                return registro
            corrida = formatear_corrida_interactiva(out, entradas)

        zona = extraer_zona_resultados(corrida, len(entradas))
        faltantes = [tok for tok in esperado if tok not in zona]
        if faltantes:
            registro["corrida"] = corrida
            registro["error"] = f"Salida inesperada. Faltan {faltantes} en:\n{zona}"
            return registro

        registro["corrida"] = corrida
        registro["exito"] = True
        return registro

    except subprocess.TimeoutExpired:
        registro["error"] = "Tiempo de ejecucion excedido (posible bucle infinito o espera de entrada)"
        return registro
    except Exception as exc:
        registro["error"] = f"Excepcion inesperada: {exc}"
        return registro


def main():
    parser = argparse.ArgumentParser(description="Compila, ejecuta y verifica los programas.")
    parser.add_argument("--desde", type=int, default=1, help="Problema inicial (inclusive)")
    parser.add_argument("--hasta", type=int, default=102, help="Problema final (inclusive)")
    parser.add_argument(
        "--lenguajes",
        nargs="+",
        default=LENGUAJES,
        choices=LENGUAJES,
        help="Lenguajes a verificar",
    )
    parser.add_argument("--guardar", action="store_true", help="Guardar resultados en corridas/resultados_verificados.json")
    parser.add_argument("--hilos", type=int, default=6, help="Numero de hilos paralelos")
    args = parser.parse_args()

    problemas = json.loads(CATALOGO.read_text(encoding="utf-8"))
    seleccion = [p for p in problemas if args.desde <= p["id"] <= args.hasta]

    inicio = time.time()
    dir_temp = tempfile.mkdtemp(prefix="pi_verif_")
    resultados = []

    try:
        tareas = [(p, lang) for p in seleccion for lang in args.lenguajes]
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.hilos) as pool:
            futuros = [pool.submit(ejecutar_uno, p, lang, dir_temp) for p, lang in tareas]
            for fut in concurrent.futures.as_completed(futuros):
                resultados.append(fut.result())
    finally:
        shutil.rmtree(dir_temp, ignore_errors=True)

    resultados.sort(key=lambda r: (r["id"], LENGUAJES.index(r["lenguaje"])))
    total = len(resultados)
    exitosos = sum(1 for r in resultados if r["exito"])
    fallidos = [r for r in resultados if not r["exito"]]
    duracion = time.time() - inicio

    print(f"=== VERIFICACION COMPLETADA EN {duracion:.1f}s: {exitosos}/{total} EXITOSOS ===")
    for r in fallidos:
        print(f"[FALLO] Problema {r['id']:03d} ({r['lenguaje']}): {r['error']}")

    if args.guardar:
        por_problema = {}
        for r in resultados:
            clave = str(r["id"])
            por_problema.setdefault(clave, {})[r["lenguaje"]] = {
                "archivo": r["archivo"],
                "comando": r["comando"],
                "corrida": r["corrida"],
                "exito": r["exito"],
                "error": r["error"],
            }
        SALIDA_JSON.parent.mkdir(parents=True, exist_ok=True)
        SALIDA_JSON.write_text(
            json.dumps(
                {
                    "total_programas": total,
                    "exitosos": exitosos,
                    "fallidos": len(fallidos),
                    "resultados": por_problema,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"Resultados guardados en: {SALIDA_JSON}")

    sys.exit(0 if not fallidos else 1)


if __name__ == "__main__":
    main()
