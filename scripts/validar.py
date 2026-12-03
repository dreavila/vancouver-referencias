#!/usr/bin/env python3
"""Valida estructura del curso. Se ejecuta en CI y en local."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUERIDOS = ["00-objetivos.md", "01-teoria.md", "02-ejemplos.md",
              "03-ejercicios.md", "04-evaluacion.md", "README.md"]
errores = []

def main():
    try:
        import yaml
        curso = yaml.safe_load((ROOT / "docs" / "curso.yml").read_text(encoding="utf-8"))["curso"]
    except Exception as e:
        errores.append(f"curso.yml inválido: {e}"); curso = {}

    for nivel in curso.get("niveles", []):
        for slug in nivel.get("modulos", []):
            carpeta = ROOT / "docs" / slug
            if not carpeta.is_dir():
                errores.append(f"Falta carpeta: {slug}/")
                continue
            for req in REQUERIDOS:
                if not (carpeta / req).exists():
                    errores.append(f"{slug}/ falta archivo: {req}")
            if not (carpeta / "audio").is_dir():
                errores.append(f"{slug}/ falta carpeta audio/")

    if errores:
        print("\n".join(f"✗ {e}" for e in errores))
        sys.exit(1)
    print("✓ Estructura del curso válida.")

if __name__ == "__main__":
    main()
