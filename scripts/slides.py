#!/usr/bin/env python3
"""Genera diapositivas HTML autocontenidas desde 01-teoria.md.

Uso: python scripts/slides.py modulo-01 [--engine html|manim]
"""
import argparse, html, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def md_a_diapositivas(md):
    """Separa el markdown por encabezados ## (cada uno = una diapositiva).
    Omite el frontmatter YAML; el primer # es el titulo general."""
    slides, titulo, cuerpo = [], "Curso", []
    titulo_seccion, en_frontmatter = "Introduccion", 0
    for linea in md.splitlines():
        if linea.strip() == "---":
            en_frontmatter += 1
            continue
        if en_frontmatter == 1:
            continue  # dentro del frontmatter
        if linea.startswith("# "):
            titulo = linea[2:].strip()
        elif linea.startswith("## "):
            if cuerpo:
                slides.append((titulo_seccion, chr(10).join(cuerpo)))
            titulo_seccion, cuerpo = linea[3:].strip(), []
        else:
            cuerpo.append(linea)
    if cuerpo:
        slides.append((titulo_seccion, chr(10).join(cuerpo)))
    return titulo, slides

def deck_html(titulo, slides):
    items = "".join(
        f'<section><h2>{html.escape(t)}</h2><div class="c">{html.escape(c)[:600]}</div></section>'
        for t, c in slides)
    return """<!doctype html><html><head><meta charset="utf-8">
<title>%s</title><style>
body{{margin:0;font:24px/1.5 system-ui;background:#0f172a;color:#e2e8f0}}
section{{min-height:100vh;padding:8vh 10vw;box-sizing:border-box;display:flex;flex-direction:column}}
h2{{color:#38bdf8}} .c{{white-space:pre-wrap}} nav{{position:fixed;bottom:1em;right:1em;opacity:.6}}
</style></head><body>%s<nav>&larr; &rarr; para navegar</nav>
<script>addEventListener('keydown',e=>{{const s=[...document.querySelectorAll('section')];
const i=Math.max(0,s.findIndex(x=>x.getBoundingClientRect().top>=-1));
if(e.key==='ArrowRight')s[Math.min(s.length-1,i+1)].scrollIntoView();
if(e.key==='ArrowLeft')s[Math.max(0,i-1)].scrollIntoView();}})</script></body></html>""" % (
        html.escape(titulo), items)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modulo"); ap.add_argument("--engine", default="html")
    args = ap.parse_args()
    teoria = ROOT / "docs" / args.modulo / "01-teoria.md"
    if not teoria.exists():
        sys.exit(f"No existe {teoria}")
    titulo, slides = md_a_diapositivas(teoria.read_text(encoding="utf-8"))
    outdir = ROOT / "docs" / args.modulo / "slides"; outdir.mkdir(exist_ok=True)

    if args.engine == "html":
        (outdir / "deck.html").write_text(deck_html(titulo, slides), encoding="utf-8")
        print(f"✓ {outdir / 'deck.html'}  ({len(slides)} diapositivas)")
    elif args.engine == "manim":
        print("Manim no está incluido en este scaffold; instala manim y adapta "
              "este módulo para animaciones conceptuales (ver propuesta Fase 3).")

if __name__ == "__main__":
    main()
