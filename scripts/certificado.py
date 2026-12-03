#!/usr/bin/env python3
"""Genera certificado PDF si el alumno completo el ultimo hito de progreso.md.

Uso: python scripts/certificado.py progreso.md "Nombre del Alumno" [--titulo "Titulo"]
"""
import argparse, hashlib, re, sys
from pathlib import Path

def ultimo_hito_completado(md: str) -> bool:
    lineas = [l for l in md.splitlines() if "Modulo" in l or "certificado" in l]
    return any(re.match(r"^\s*-\s*\[x\]", l, re.I) for l in lineas)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("progreso", type=Path)
    ap.add_argument("nombre")
    ap.add_argument("--titulo", default="este curso autogestionado")
    ap.add_argument("--dest", type=Path, default=None)
    args = ap.parse_args()
    contenido = args.progreso.read_text(encoding="utf-8")
    if not ultimo_hito_completado(contenido):
        sys.exit("X El ultimo hito no esta marcado [x] - no se emite certificado.")
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4, landscape
    except ImportError:
        sys.exit("Falta reportlab:  pip install reportlab")
    dest = args.dest or Path("certificado-" + args.nombre.replace(" ", "-") + ".pdf")
    c = canvas.Canvas(str(dest), pagesize=landscape(A4))
    w, h = landscape(A4)
    c.setFont("Helvetica-Bold", 28); c.drawCentredString(w/2, h*0.72, "Certificado de finalizacion")
    c.setFont("Helvetica", 22); c.drawCentredString(w/2, h*0.55, args.nombre)
    c.setFont("Helvetica", 14)
    c.drawCentredString(w/2, h*0.42, "ha completado " + args.titulo)
    verif = hashlib.sha256(contenido.encode("utf-8")).hexdigest()[:12]
    c.setFont("Helvetica", 10)
    c.drawCentredString(w/2, h*0.34, "Verificacion: sha256:" + verif + " - " + args.progreso.name)
    c.save()
    print("OK " + str(dest))

if __name__ == "__main__":
    main()
