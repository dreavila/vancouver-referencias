#!/usr/bin/env python3
"""Convierte guiones en audio (edge-tts; fallback ElevenLabs).

Uso: python scripts/tts.py modulo-01 [--voz es-MX-DaliaNeural]
"""
import argparse, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def limpiar_texto(t):
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)  # enlaces -> texto
    t = re.sub(r"[*_`]", "", t)                            # marcado simple
    return re.sub(r"\s+", " ", t).strip()

def dividir_guion(md):
    """Pistas separadas por '## '. Omite titulos, notas '>' y frontmatter."""
    pistas, actual = [], []
    en_fm = 0
    for linea in md.splitlines():
        s = linea.strip()
        if s == "---":
            en_fm += 1
            continue
        if en_fm == 1 or s.startswith(">") or s.startswith("# "):
            continue
        if s.startswith("## "):
            if actual:
                pistas.append(" ".join(actual))
                actual = []
            continue
        if s:
            actual.append(s)
    if actual:
        pistas.append(" ".join(actual))
    return [limpiar_texto(p) for p in pistas if limpiar_texto(p)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modulo")
    ap.add_argument("--voz", default="es-MX-DaliaNeural")
    ap.add_argument("--engine", choices=["edge", "elevenlabs"], default="edge")
    args = ap.parse_args()

    guion = ROOT / "docs" / args.modulo / "audio" / "guion-L1.md"
    if not guion.exists():
        sys.exit("No existe " + str(guion))
    out = ROOT / "docs" / args.modulo / "audio"
    out.mkdir(exist_ok=True)
    pistas = dividir_guion(guion.read_text(encoding="utf-8"))
    if not pistas:
        sys.exit("Guion sin pistas de texto")

    if args.engine == "edge":
        for i, texto in enumerate(pistas, 1):
            dest = out / ("pista-%02d.mp3" % i)
            subprocess.run(["edge-tts", "--voice", args.voz,
                            "--text", texto, "--write-media", str(dest)],
                           check=True, timeout=120)
            print("OK %s (%d palabras ~%.1f min)" % (dest.name, len(texto.split()), len(texto.split())/150))
    else:
        import os, urllib.request, json
        key = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("Falta ELEVENLABS_API_KEY")
        for i, texto in enumerate(pistas, 1):
            req = urllib.request.Request(
                "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM",
                data=json.dumps({"text": texto,
                                 "voice_settings": {"stability": 0.5, "similarity_boost": 0.7}}).encode(),
                headers={"xi-api-key": key, "Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r, open(out / ("pista-%02d.mp3" % i), "wb") as f:
                f.write(r.read())
            print("OK pista-%02d.mp3 (ElevenLabs)" % i)

if __name__ == "__main__":
    main()
