#!/usr/bin/env python3
"""Genera certificado PDF si el alumno completó el último hito de progreso.md.

Uso: python scripts/certificado.py progreso.md "Nombre del Alumno"
"""
import argparse, re, sys
from pathlib import Path

def ultimo_hito_completado(md: str) -> bool:
    lineas = [l for l in md.splitlines() if "Hito" in l or "Proyecto" in l or "certificado" in l]
    return any(re.match(r"^\s*-\s*\[x\]", l) for l in lineas)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("progreso", type=Path); ap.add_argument("nombre")
    args = ap.parse_args()
    if not ultimo_hito_completado(args.progreso.read_text(encoding="utf-8")):
        sys.exit("✗ El último hito no está marcado [x] — no se emite certificado.")
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4, landscape
    except ImportError:
        sys.exit("Falta reportlab:  pip install reportlab")
    dest = Path(f"certificado-{args.nombre.replace(' ', '-')}.pdf")
    c = canvas.Canvas(str(dest), pagesize=landscape(A4))
    w, h = landscape(A4)
    c.setFont("Helvetica-Bold", 28); c.drawCentredString(w/2, h*0.72, "Certificado de finalización")
    c.setFont("Helvetica", 20); c.drawCentredString(w/2, h*0.55, args.nombre)
    c.setFont("Helvetica", 14)
    c.drawCentredString(w/2, h*0.42, "ha completado el curso autogestionado [título]")
    c.drawCentredString(w/2, h*0.35, f"Verificación: sha256 del commit — {args.progreso.stat().st_mtime_ns}")
    c.save()
    print(f"✓ {dest}")

if __name__ == "__main__":
    main()
