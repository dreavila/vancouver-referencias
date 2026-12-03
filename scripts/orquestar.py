#!/usr/bin/env python3
"""Orquesta la producción de módulos con Hermes.

Modos:
  plan   -> genera un prompt por módulo en .hermes-tasks/ (para revisión)
  run    -> lanza `hermes chat -q` por módulo, en paralelo (max 4)
"""
import argparse, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / ".hermes-tasks"

def cargar_curso():
    try:
        import yaml
    except ImportError:
        sys.exit("Falta PyYAML:  pip install pyyaml")
    return yaml.safe_load((ROOT / "docs" / "curso.yml").read_text(encoding="utf-8"))

def prompt_por_modulo(curso, slug):
    styleguide = (ROOT / "docs" / "styleguide.md").read_text(encoding="utf-8")
    plantilla = (ROOT / "docs" / "_template").read_text(encoding="utf-8")
    return f"""TAREA: Redactar el módulo {slug} del curso '{curso['curso']['titulo']}'.

CONTEXTO CERRADO (no inventes fuera de esto):
- Brief del curso (relevante a tu módulo): {curso}
- Guía de estilo (obligatoria): {styleguide}
- Plantilla a replicar: {plantilla}

ENTREGABLE: crear la carpeta {slug}/ con los archivos de la plantilla,
en español, siguiendo la guía de estilo. No modifiques ningún otro archivo.

CONTRATO DE SALIDA: archivos creados, decisiones de diseño, pendientes [PENDIENTE].
"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modo", choices=["plan", "run"])
    ap.add_argument("--max-paralelos", type=int, default=4)
    args = ap.parse_args()
    curso = cargar_curso()
    modulos = [m for n in curso["curso"]["niveles"] for m in n["modulos"]]

    TASKS.mkdir(exist_ok=True)
    prompts = {}
    for slug in modulos:
        p = TASKS / f"{slug}.md"
        p.write_text(prompt_por_modulo(curso, slug), encoding="utf-8")
        prompts[slug] = p
        print(f"[plan] {slug} -> {p}")

    if args.modo == "run":
        procs, activos = {}, []
        cola = list(prompts.items())
        while cola or activos:
            while cola and len(activos) < args.max_paralelos:
                slug, p = cola.pop(0)
                cmd = ["hermes", "chat", "-q", f"Ejecuta la tarea en {p}"]
                log = open(TASKS / f"{slug}.log", "w", encoding="utf-8")
                procs[slug] = (subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT), log)
                activos.append(slug)
                print(f"[run] lanzado: {slug}")
            activos = [s for s in activos if procs[s][0].poll() is None]
            if activos:
                time.sleep(5)
        for s, (pr, log) in procs.items():
            log.close()
            print(f"[run] {s}: exit={pr.returncode} (ver .hermes-tasks/{s}.log)")

if __name__ == "__main__":
    main()
