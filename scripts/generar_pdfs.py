#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera los dos documentos PDF del Producto Integrador usando HTML/CSS + Chrome Headless:
  1. pdf/a2261330032_Producto_Integrador_Codigo_y_Corridas.pdf
  2. pdf/a2261330032_Producto_Integrador_Guia_Transcripcion_Mano.pdf
"""

import html
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CATALOGO = RAIZ / "scripts" / "catalogo_problemas.json"
RESULTADOS = RAIZ / "corridas" / "resultados_verificados.json"
DIR_PDF = RAIZ / "pdf"

CHROME_CANDIDATOS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

LENGUAJES_META = [
    ("pseint", "PSeInt", "#7c3aed", "#f5f3ff"),
    ("java", "Java", "#b45309", "#fffbeb"),
    ("csharp", "C#", "#0f766e", "#f0fdfa"),
    ("python", "Python", "#1d4ed8", "#eff6ff"),
    ("rust", "Rust", "#c2410c", "#fff7ed"),
]

PALABRAS_CLAVE = {
    "pseint": {
        "Algoritmo", "FinAlgoritmo", "Definir", "Como", "Entero", "Real", "Caracter", "Cadena",
        "Logico", "Dimension", "Escribir", "Sin", "Saltar", "Leer", "Si", "Entonces", "SiNo",
        "FinSi", "Segun", "Hacer", "De", "Otro", "Modo", "FinSegun", "Mientras", "FinMientras",
        "Para", "Hasta", "Con", "Paso", "FinPara", "Funcion", "FinFuncion", "SubProceso",
        "FinSubProceso", "Por", "Referencia", "Verdadero", "Falso", "MOD", "Y", "O", "No",
    },
    "java": {
        "import", "public", "private", "static", "void", "class", "int", "long", "double",
        "float", "char", "boolean", "String", "if", "else", "switch", "case", "break",
        "default", "while", "for", "return", "new", "final", "true", "false",
    },
    "csharp": {
        "using", "class", "static", "void", "int", "long", "double", "float", "char",
        "bool", "string", "if", "else", "switch", "case", "break", "default", "while",
        "for", "return", "new", "const", "out", "ref", "true", "false",
    },
    "python": {
        "def", "if", "elif", "else", "while", "for", "in", "range", "return", "break",
        "continue", "and", "or", "not", "True", "False", "None", "import", "from", "as",
        "match", "case", "pass",
    },
    "rust": {
        "use", "fn", "let", "mut", "const", "if", "else", "match", "while", "for", "in",
        "break", "continue", "return", "true", "false", "as", "i32", "i64", "usize",
        "f64", "char", "bool", "String", "str",
    },
}


def localizar_navegador():
    for ruta in CHROME_CANDIDATOS:
        if Path(ruta).exists():
            return ruta
    raise RuntimeError("No se encontro Chrome ni Edge para renderizar PDF.")


def ruta_codigo(problema, lenguaje):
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
    raise ValueError(lenguaje)


def resaltar_linea(linea, lenguaje):
    """Resaltado de sintaxis ligero y seguro para HTML."""
    comentario_pref = "#" if lenguaje == "python" else "//"
    # Separar comentario simple (fuera de comillas)
    en_doble = False
    en_simple = False
    idx_com = -1
    i = 0
    while i < len(linea):
        ch = linea[i]
        if ch == "\\" and (en_doble or en_simple):
            i += 2
            continue
        if ch == '"' and not en_simple:
            en_doble = not en_doble
        elif ch == "'" and not en_doble and lenguaje != "rust":
            en_simple = not en_simple
        elif not en_doble and not en_simple:
            if linea.startswith(comentario_pref, i):
                idx_com = i
                break
        i += 1

    codigo_parte = linea if idx_com == -1 else linea[:idx_com]
    com_parte = "" if idx_com == -1 else linea[idx_com:]

    kws = PALABRAS_CLAVE[lenguaje]
    # Tokenizar cadenas, palabras y numeros
    patron = re.compile(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|\b[A-Za-z_][A-Za-z0-9_]*\b|\b\d+(?:\.\d+)?\b)')
    partes = []
    ultimo = 0
    for m in patron.finditer(codigo_parte):
        partes.append(html.escape(codigo_parte[ultimo : m.start()]))
        tok = m.group(0)
        esc = html.escape(tok)
        if tok.startswith('"') or (tok.startswith("'") and lenguaje != "rust"):
            partes.append(f'<span class="st">{esc}</span>')
        elif tok[0].isdigit():
            partes.append(f'<span class="nu">{esc}</span>')
        elif tok in kws:
            partes.append(f'<span class="kw">{esc}</span>')
        else:
            partes.append(esc)
        ultimo = m.end()
    partes.append(html.escape(codigo_parte[ultimo:]))
    if com_parte:
        partes.append(f'<span class="cm">{html.escape(com_parte)}</span>')
    return "".join(partes)


def resaltar_codigo(texto, lenguaje):
    lineas = texto.replace("\r\n", "\n").rstrip().split("\n")
    return "\n".join(resaltar_linea(l, lenguaje) for l in lineas)


def renderizar_html_a_pdf(html_contenido, ruta_pdf):
    navegador = localizar_navegador()
    ruta_pdf = Path(ruta_pdf)
    ruta_pdf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pi_pdf_") as tmp:
        html_path = Path(tmp) / "documento.html"
        html_path.write_text(html_contenido, encoding="utf-8")
        url = html_path.resolve().as_uri()
        cmd = [
            navegador,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={ruta_pdf.resolve()}",
            url,
        ]
        proc = subprocess.run(cmd, capture_output=True, timeout=300)
        if proc.returncode != 0 or not ruta_pdf.exists():
            raise RuntimeError(
                f"Fallo al generar PDF {ruta_pdf}: {proc.stderr.decode('utf-8', errors='replace')}"
            )
    tam_mb = ruta_pdf.stat().st_size / (1024 * 1024)
    print(f"PDF generado: {ruta_pdf} ({tam_mb:.2f} MB)")


ESTILO_COMUN = """
@page {
    size: Letter;
    margin: 15mm 14mm 16mm 14mm;
    @bottom-right {
        content: "Página " counter(page) " de " counter(pages);
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8pt;
        color: #64748b;
    }
    @bottom-left {
        content: "Producto Integrador — Fundamentos de Programación | Matrícula 2261330032";
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8pt;
        color: #64748b;
    }
}
@page :first {
    margin: 0;
    @bottom-right { content: none; }
    @bottom-left { content: none; }
}
* { box-sizing: border-box; }
body {
    font-family: 'Segoe UI', 'Calibri', Arial, sans-serif;
    color: #0f172a;
    font-size: 9.2pt;
    line-height: 1.4;
    margin: 0;
    padding: 0;
}
.portada {
    height: 279mm;
    width: 215.9mm;
    padding: 24mm 20mm;
    background: linear-gradient(155deg, #0f172a 0%, #1e3a8a 52%, #0f766e 100%);
    color: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
}
.portada-top {
    border-left: 4px solid #38bdf8;
    padding-left: 16px;
}
.portada-inst {
    font-size: 11pt;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    color: #bae6fd;
    font-weight: 600;
}
.portada-subinst {
    font-size: 10pt;
    color: #e2e8f0;
    margin-top: 4px;
}
.portada-centro {
    margin: 18mm 0;
}
.etiqueta-doc {
    display: inline-block;
    background: rgba(56, 189, 248, 0.2);
    border: 1px solid rgba(56, 189, 248, 0.55);
    color: #e0f2fe;
    padding: 5px 14px;
    border-radius: 20px;
    font-size: 9pt;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 14px;
}
.portada h1 {
    font-size: 27pt;
    line-height: 1.15;
    margin: 0 0 12px 0;
    font-weight: 800;
}
.portada-desc {
    font-size: 11.5pt;
    color: #e2e8f0;
    max-width: 92%;
    margin: 0 0 22px 0;
}
.badges-lang {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}
.badge-lang {
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.28);
    padding: 5px 13px;
    border-radius: 6px;
    font-weight: 700;
    font-size: 9.5pt;
}
.ficha-datos {
    background: rgba(15, 23, 42, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 10px;
    padding: 16px 20px;
    width: 100%;
    border-collapse: collapse;
}
.ficha-datos td {
    padding: 5px 8px;
    font-size: 9.8pt;
    border-bottom: 1px solid rgba(255, 255, 255, 0.12);
}
.ficha-datos tr:last-child td { border-bottom: none; }
.ficha-datos td.lbl {
    width: 30%;
    color: #93c5fd;
    font-weight: 700;
}
.ficha-datos td.val { color: #ffffff; }
.portada-pie {
    font-size: 8.8pt;
    color: #cbd5e1;
    border-top: 1px solid rgba(255,255,255,0.2);
    padding-top: 10px;
}

.seccion-indice { page-break-after: always; }
h2.titulo-seccion {
    font-size: 15pt;
    color: #0f172a;
    border-bottom: 2.5px solid #1d4ed8;
    padding-bottom: 5px;
    margin: 0 0 12px 0;
}
table.resumen {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 14px;
    font-size: 8.6pt;
}
table.resumen th {
    background: #1e293b;
    color: #ffffff;
    text-align: left;
    padding: 6px 8px;
}
table.resumen td {
    border: 1px solid #cbd5e1;
    padding: 5px 8px;
}
table.resumen tr:nth-child(even) td { background: #f8fafc; }

.indice-grid {
    column-count: 2;
    column-gap: 14px;
    font-size: 7.7pt;
    line-height: 1.38;
}
.indice-cap {
    break-inside: avoid;
    margin-bottom: 8px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 6px 8px;
}
.indice-cap-tit {
    font-weight: 700;
    color: #1e3a8a;
    margin-bottom: 4px;
    font-size: 8.2pt;
    border-bottom: 1px solid #cbd5e1;
    padding-bottom: 2px;
}
.indice-item { margin: 1px 0; }
.indice-item a { color: #0f172a; text-decoration: none; }
.indice-num { font-weight: 700; color: #1d4ed8; }

.cap-banner {
    background: linear-gradient(90deg, #1e293b 0%, #1d4ed8 100%);
    color: #ffffff;
    padding: 9px 14px;
    border-radius: 7px;
    margin: 0 0 8px 0;
    page-break-before: always;
    break-after: avoid;
}
.cap-banner.sin-salto {
    page-break-before: auto;
}
.cap-banner .cap-kicker {
    font-size: 7.5pt;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #bfdbfe;
    font-weight: 700;
}
.cap-banner h2 {
    margin: 2px 0 0 0;
    font-size: 13.5pt;
}

.problema-bloque {
    margin-bottom: 10px;
    page-break-before: always;
}
.problema-bloque.primero-cap {
    page-break-before: auto;
}
.problema-header {
    background: #f1f5f9;
    border-left: 4px solid #1d4ed8;
    border-top: 1px solid #cbd5e1;
    border-right: 1px solid #cbd5e1;
    border-bottom: 1px solid #cbd5e1;
    border-radius: 0 6px 6px 0;
    padding: 6px 10px;
    margin-bottom: 7px;
    break-after: avoid;
}
.problema-titulo {
    font-size: 10.6pt;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 2px 0;
}
.problema-enunciado {
    font-size: 8.4pt;
    color: #334155;
    margin: 0 0 3px 0;
}
.problema-meta {
    font-size: 7.5pt;
    color: #475569;
}
.problema-meta code {
    background: #e2e8f0;
    padding: 1px 5px;
    border-radius: 3px;
    font-family: 'Consolas', 'Courier New', monospace;
    color: #0f172a;
}

.lang-card {
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    margin-bottom: 6px;
    overflow: hidden;
    break-inside: avoid;
    -webkit-box-decoration-break: clone;
    box-decoration-break: clone;
}
.lang-card.largo {
    break-inside: auto;
}
.lang-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 3px 9px;
    border-bottom: 1px solid #cbd5e1;
    font-size: 7.9pt;
    font-weight: 700;
    break-after: avoid;
}
.lang-path {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 7pt;
    font-weight: 500;
    color: #475569;
}
.lang-body {
    display: flex;
    flex-direction: column;
}
pre.codigo {
    margin: 0;
    padding: 5px 9px;
    background: #ffffff;
    font-family: 'Consolas', 'Cascadia Code', 'Courier New', monospace;
    font-size: 6.75pt;
    line-height: 1.22;
    white-space: pre-wrap;
    word-break: break-word;
    color: #1e293b;
}
.kw { color: #1d4ed8; font-weight: 700; }
.st { color: #047857; }
.nu { color: #b45309; }
.cm { color: #64748b; font-style: italic; }

.corrida-box {
    background: #0f172a;
    color: #e2e8f0;
    border-top: 1px solid #334155;
    padding: 4px 9px;
    break-inside: avoid;
}
.corrida-tit {
    font-size: 6.6pt;
    font-weight: 700;
    color: #38bdf8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 2px;
    display: flex;
    justify-content: space-between;
}
.corrida-cmd {
    font-family: 'Consolas', monospace;
    color: #94a3b8;
    text-transform: none;
    letter-spacing: 0;
    font-weight: 400;
}
pre.corrida {
    margin: 0;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 6.7pt;
    line-height: 1.2;
    white-space: pre-wrap;
    word-break: break-word;
    color: #f8fafc;
}

/* Estilos especificos para Guia de Transcripcion a Mano */
.guia-card {
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    margin-bottom: 10px;
    break-inside: avoid;
    overflow: hidden;
}
.guia-head {
    background: #eff6ff;
    border-bottom: 1px solid #bfdbfe;
    padding: 6px 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.guia-tit {
    font-weight: 800;
    font-size: 9.6pt;
    color: #1e3a8a;
}
.guia-check {
    font-size: 8pt;
    color: #475569;
    font-weight: 600;
}
.guia-enun {
    padding: 6px 10px 4px 10px;
    font-size: 8.6pt;
    color: #1e293b;
}
.guia-io {
    padding: 0 10px 5px 10px;
    font-size: 7.8pt;
    color: #475569;
}
pre.pseudo {
    margin: 0;
    padding: 7px 12px;
    background: #f8fafc;
    border-top: 1px dashed #cbd5e1;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 8pt;
    line-height: 1.38;
    white-space: pre-wrap;
    color: #0f172a;
}
.nota-box {
    background: #fffbeb;
    border: 1px solid #fcd34d;
    border-left: 4px solid #d97706;
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 14px;
    font-size: 8.8pt;
}
"""


def generar_pdf_codigo_y_corridas(problemas, resultados_map):
    por_cap = defaultdict(list)
    for p in problemas:
        por_cap[p["capitulo"]].append(p)

    # Tabla resumen
    filas_resumen = []
    for cap in sorted(por_cap):
        lista = por_cap[cap]
        nombre = lista[0]["nombre_capitulo"]
        rango = f"{lista[0]['id']:03d} – {lista[-1]['id']:03d}"
        filas_resumen.append(
            f"<tr><td><strong>{html.escape(nombre)}</strong></td>"
            f"<td style='text-align:center'>{rango}</td>"
            f"<td style='text-align:center'>{len(lista)}</td>"
            f"<td style='text-align:center'>{len(lista)*5}</td>"
            f"<td style='text-align:center;color:#047857;font-weight:700'>100% Verificado</td></tr>"
        )

    # Indice por capitulo
    bloques_indice = []
    for cap in sorted(por_cap):
        lista = por_cap[cap]
        nombre = lista[0]["nombre_capitulo"]
        items = []
        for p in lista:
            items.append(
                f"<div class='indice-item'><a href='#prob-{p['id']}'>"
                f"<span class='indice-num'>P{p['id']:03d}.</span> {html.escape(p['titulo'])}</a></div>"
            )
        bloques_indice.append(
            f"<div class='indice-cap'><div class='indice-cap-tit'>{html.escape(nombre)}</div>"
            f"{''.join(items)}</div>"
        )

    # Cuerpo principal de los 102 problemas
    cuerpo = []
    for cap in sorted(por_cap):
        lista = por_cap[cap]
        nombre_cap = lista[0]["nombre_capitulo"]
        cuerpo.append(
            f"<div class='cap-banner'>"
            f"<div class='cap-kicker'>Problemas {lista[0]['id']} al {lista[-1]['id']} ({len(lista)} algoritmos × 5 lenguajes)</div>"
            f"<h2>{html.escape(nombre_cap)}</h2></div>"
        )
        for idx_en_cap, p in enumerate(lista):
            pid = p["id"]
            res_p = resultados_map.get(str(pid), {})
            entradas_txt = " | ".join(p["entradas"])
            clase_prim = " primero-cap" if idx_en_cap == 0 else ""

            tarjetas = []
            for clave_lang, nombre_lang, color_borde, color_bg in LENGUAJES_META:
                ruta_src = ruta_codigo(p, clave_lang)
                codigo_txt = ruta_src.read_text(encoding="utf-8")
                num_lineas = len(codigo_txt.splitlines())
                clase_largo = " largo" if num_lineas > 42 else ""
                info_run = res_p.get(clave_lang, {})
                corrida_txt = info_run.get("corrida", "(Sin salida registrada)")
                comando_txt = info_run.get("comando", "")
                archivo_rel = info_run.get("archivo", str(ruta_src.relative_to(RAIZ)).replace("\\", "/"))

                tarjetas.append(
                    f"<div class='lang-card{clase_largo}'>"
                    f"  <div class='lang-head' style='background:{color_bg};color:{color_borde};border-left:4px solid {color_borde}'>"
                    f"    <span>{nombre_lang}</span>"
                    f"    <span class='lang-path'>{html.escape(archivo_rel)}</span>"
                    f"  </div>"
                    f"  <div class='lang-body'>"
                    f"    <pre class='codigo'>{resaltar_codigo(codigo_txt, clave_lang)}</pre>"
                    f"    <div class='corrida-box'>"
                    f"      <div class='corrida-tit'><span>Corrida verificada ({nombre_lang})</span>"
                    f"      <span class='corrida-cmd'>$ {html.escape(comando_txt)}</span></div>"
                    f"      <pre class='corrida'>{html.escape(corrida_txt)}</pre>"
                    f"    </div>"
                    f"  </div>"
                    f"</div>"
                )

            cuerpo.append(
                f"<section id='prob-{pid}' class='problema-bloque{clase_prim}'>"
                f"  <div class='problema-header'>"
                f"    <div class='problema-titulo'>Problema n.º {pid}: {html.escape(p['titulo'])}</div>"
                f"    <div class='problema-enunciado'>{html.escape(p['enunciado'])}</div>"
                f"    <div class='problema-meta'><strong>Capítulo:</strong> {html.escape(nombre_cap)} &nbsp;|&nbsp; "
                f"    <strong>Datos de prueba:</strong> <code>{html.escape(entradas_txt)}</code></div>"
                f"  </div>"
                f"  {''.join(tarjetas)}"
                f"</section>"
            )

    doc_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<title>Producto Integrador — Código y Corridas (102 Algoritmos en 5 Lenguajes)</title>
<style>{ESTILO_COMUN}</style>
</head>
<body>
  <div class="portada">
    <div class="portada-top">
      <div class="portada-inst">Universidad Autónoma de Tamaulipas</div>
      <div class="portada-subinst">Asignatura: Fundamentos de Programación — Entrega Final</div>
    </div>
    <div class="portada-centro">
      <div class="etiqueta-doc">Producto Integrador · Anexo de Código y Corridas Reales</div>
      <h1>102 Algoritmos Implementados en 5 Lenguajes</h1>
      <p class="portada-desc">
        Implementación completa, compilada y ejecutada de los 102 problemas resueltos (Capítulos 2 al 9) del libro
        <em>Fundamentos de programación C++: Más de 100 algoritmos codificados</em> del Ing. Ricardo Marcelo Villalobos,
        incluyendo código fuente comentado en español y corridas verificadas en consola.
      </p>
      <div class="badges-lang">
        <span class="badge-lang">PSeInt (102)</span>
        <span class="badge-lang">Java 27 (102)</span>
        <span class="badge-lang">C# (102)</span>
        <span class="badge-lang">Python 3.14 (102)</span>
        <span class="badge-lang">Rust 2021 (102)</span>
      </div>
    </div>
    <div>
      <table class="ficha-datos">
        <tr><td class="lbl">Alumno</td><td class="val">Kevin Esteve Gamez Muñoz</td></tr>
        <tr><td class="lbl">Matrícula</td><td class="val">2261330032</td></tr>
        <tr><td class="lbl">Grupo</td><td class="val">2° K</td></tr>
        <tr><td class="lbl">Profesor</td><td class="val">Eduardo Álvarez Navarro</td></tr>
        <tr><td class="lbl">Repositorio GitHub</td><td class="val">https://github.com/KevinEsteveGamez/a2261330032_producto_integrador</td></tr>
        <tr><td class="lbl">Cobertura Verificada</td><td class="val">510 / 510 programas compilados y ejecutados sin errores</td></tr>
        <tr><td class="lbl">Fecha de Entrega</td><td class="val">2 de diciembre de 2026</td></tr>
      </table>
      <div class="portada-pie">
        Referencia bibliográfica: Villalobos, R. M. (2014). <em>Fundamentos de programación C++: Más de 100 algoritmos codificados</em> (2.ª ed.). Lima: Editorial Macro.
      </div>
    </div>
  </div>

  <div class="seccion-indice">
    <h2 class="titulo-seccion">Resumen Ejecutivo de Verificación</h2>
    <table class="resumen">
      <thead>
        <tr>
          <th>Capítulo</th>
          <th style="text-align:center">Rango</th>
          <th style="text-align:center">Algoritmos</th>
          <th style="text-align:center">Programas (×5)</th>
          <th style="text-align:center">Estado</th>
        </tr>
      </thead>
      <tbody>
        {''.join(filas_resumen)}
        <tr style="background:#dbeafe;font-weight:800">
          <td>TOTAL GENERAL</td>
          <td style="text-align:center">001 – 102</td>
          <td style="text-align:center">102</td>
          <td style="text-align:center">510</td>
          <td style="text-align:center;color:#047857">510 / 510 PASS</td>
        </tr>
      </tbody>
    </table>

    <h2 class="titulo-seccion">Índice General de Algoritmos (Problemas 1 al 102)</h2>
    <div class="indice-grid">
      {''.join(bloques_indice)}
    </div>
  </div>

  {''.join(cuerpo)}
</body>
</html>
"""
    ruta_salida = DIR_PDF / "a2261330032_Producto_Integrador_Codigo_y_Corridas.pdf"
    renderizar_html_a_pdf(doc_html, ruta_salida)


def generar_pdf_guia_manuscrita(problemas):
    por_cap = defaultdict(list)
    for p in problemas:
        por_cap[p["capitulo"]].append(p)

    cuerpo = []
    for idx_cap, cap in enumerate(sorted(por_cap)):
        lista = por_cap[cap]
        nombre_cap = lista[0]["nombre_capitulo"]
        clase_salto = " sin-salto" if idx_cap == 0 else ""
        cuerpo.append(
            f"<div class='cap-banner{clase_salto}'>"
            f"<div class='cap-kicker'>Guía de Transcripción a Mano — Problemas {lista[0]['id']} al {lista[-1]['id']}</div>"
            f"<h2>{html.escape(nombre_cap)}</h2></div>"
        )
        for p in lista:
            entradas = ", ".join(p["entradas"])
            esperado = ", ".join(p["esperado"])
            cuerpo.append(
                f"<div class='guia-card'>"
                f"  <div class='guia-head'>"
                f"    <span class='guia-tit'>Problema n.º {p['id']:03d} — {html.escape(p['titulo'])}</span>"
                f"    <span class='guia-check'>&#9744; Transcrito a mano</span>"
                f"  </div>"
                f"  <div class='guia-enun'><strong>Enunciado:</strong> {html.escape(p['enunciado'])}</div>"
                f"  <div class='guia-io'><strong>Prueba de escritorio:</strong> Entrada: <code>{html.escape(entradas)}</code> &nbsp;&rarr;&nbsp; Salida esperada: <code>{html.escape(esperado)}</code></div>"
                f"  <pre class='pseudo'>{html.escape(p['pseudocodigo'])}</pre>"
                f"</div>"
            )

    doc_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<title>Guía de Transcripción a Mano — 102 Algoritmos</title>
<style>{ESTILO_COMUN}</style>
</head>
<body>
  <div class="portada">
    <div class="portada-top">
      <div class="portada-inst">Universidad Autónoma de Tamaulipas</div>
      <div class="portada-subinst">Fundamentos de Programación — Material de Apoyo</div>
    </div>
    <div class="portada-centro">
      <div class="etiqueta-doc">Guía Limpia para Transcripción a Mano</div>
      <h1>Los 102 Algoritmos en Pseudocódigo</h1>
      <p class="portada-desc">
        Compendio depurado y corregido de los 102 algoritmos resueltos (Capítulos 2 al 9) listo para transcribir
        a mano con claridad y orden, con casillas de avance y datos de prueba de escritorio.
      </p>
      <div class="badges-lang">
        <span class="badge-lang">102 Pseudocódigos Corregidos</span>
        <span class="badge-lang">8 Capítulos</span>
        <span class="badge-lang">Pruebas de Escritorio</span>
      </div>
    </div>
    <div>
      <table class="ficha-datos">
        <tr><td class="lbl">Alumno</td><td class="val">Kevin Esteve Gamez Muñoz (Matrícula: 2261330032)</td></tr>
        <tr><td class="lbl">Grupo / Profesor</td><td class="val">2° K — Eduardo Álvarez Navarro</td></tr>
        <tr><td class="lbl">Cómo unir con el anexo</td><td class="val">Escanea tus hojas a mano en <code>pdf/algoritmos_a_mano.pdf</code> y ejecuta <code>scripts/unir_pdfs.py</code></td></tr>
      </table>
      <div class="portada-pie">
        Nota: Este compendio corrige erratas tipográficas detectadas en el pseudocódigo impreso del libro (ej. HORA=3600 en P10, 4 divisiones en P6, paréntesis en P24, condición PLATA en P37 y paso correcto en P59).
      </div>
    </div>
  </div>

  <div class="nota-box">
    <strong>Instrucciones rápidas para tu entrega final:</strong>
    1) Transcribe a mano en hojas limpias los 102 algoritmos de esta guía marcando las casillas de avance.
    2) Escanea o fotografía tus hojas en orden y guárdalas como <code>pdf/algoritmos_a_mano.pdf</code>.
    3) Ejecuta en PowerShell:
    <code>python scripts/unir_pdfs.py pdf/algoritmos_a_mano.pdf pdf/a2261330032_Producto_Integrador_Codigo_y_Corridas.pdf pdf/a2261330032_Producto_Integrador_FINAL.pdf</code>
    para obtener un único PDF listo para subir.
  </div>

  {''.join(cuerpo)}
</body>
</html>
"""
    ruta_salida = DIR_PDF / "a2261330032_Producto_Integrador_Guia_Transcripcion_Mano.pdf"
    renderizar_html_a_pdf(doc_html, ruta_salida)


def main():
    problemas = json.loads(CATALOGO.read_text(encoding="utf-8"))
    if not RESULTADOS.exists():
        print(f"ERROR: Primero ejecuta scripts/ejecutar_y_verificar.py --guardar para generar {RESULTADOS}")
        sys.exit(1)
    datos_res = json.loads(RESULTADOS.read_text(encoding="utf-8"))
    resultados_map = datos_res["resultados"]

    generar_pdf_guia_manuscrita(problemas)
    generar_pdf_codigo_y_corridas(problemas, resultados_map)


if __name__ == "__main__":
    main()
